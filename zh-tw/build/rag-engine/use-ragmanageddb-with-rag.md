---
title: "搭配 RAG 使用 RagManagedDb"
original_title: "Use RagManagedDb with RAG"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag"
lastmod: "2026-11-20T00:24:58+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與 CMEK。不支援資料落地（data residency）與 AXT 安全控制。
由 RAG Engine 代管的 Spanner 執行個體用作向量資料庫，已正式推出（GA）並啟用計費。詳情請參閱 [Gemini Enterprise Agent Platform 上的 RAG Engine 計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing)。

本頁說明 Gemini Enterprise Agent Platform 上的 RAG Engine 如何使用 `RagManagedDb`。`RagManagedDb` 是企業級的向量資料庫，用來儲存與管理文件的向量表示。接著，向量資料庫會根據文件與指定查詢之間的語意相似度，檢索出相關文件。

此外，本頁也會說明如何實作 CMEK。

> [!IMPORTANT]
> **重要：** `RagManagedDb` 為預設使用的後端，底層採用 Spanner。客戶將依 Google 代管的 Spanner 執行個體付費；該執行個體是在 Google 租戶專案中以標準 Spanner SKU 佈建。

## 管理檢索策略

`RagManagedDb` 提供以下檢索策略，以支援您的 RAG 使用情境：

| **檢索策略** | **說明** |   |
|---|---|---|
| k 近鄰（KNN）（預設） | 比較 RAG 語料庫中的所有資料點，找出確切的最近鄰居。如果在建立 RAG 語料庫時未指定策略，預設使用 KNN 檢索策略。 | - 在檢索時驗證完美的召回率（1.0）。 - 非常適合對召回率敏感的應用程式。 - 非常適合中小型 RAG 語料庫，存放的 RAG 檔案少於 10,000 個。 - 需要搜尋每一個資料點，因此延遲會隨語料庫中的 RAG 檔案數量增加。 |
| 近似最近鄰（ANN） | 使用近似技術，比 KNN 技術更快找到相似的鄰居。 | - 大幅降低大型 RAG 語料庫的查詢延遲。 - 由於使用近似技術，召回率略為降低。 - 當 RAG 語料庫較大（約超過 10,000 個 RAG 檔案）時非常有效。 - 您可以接受多少召回率損失取決於使用情境，但在大多數大規模情境中，以些許召回率換取更佳的查詢效能是可接受的取捨。 |

### 使用 KNN `RagManagedDb` 建立 RAG 語料庫

以下程式碼範例示範如何使用 KNN `RagManagedDb` 建立 RAG 語料庫。

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION
DISPLAY_NAME = YOUR_RAG_CORPUS_DISPLAY_NAME

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

vector_db = rag.RagManagedDb(retrieval_strategy=rag.KNN())
rag_corpus = rag.create_corpus(
    display_name=DISPLAY_NAME, backend_config=rag.RagVectorDbConfig(vector_db=vector_db))
```

### REST

請替換以下變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的地區。
- **<var translate="no">CORPUS_DISPLAY_NAME</var>**：RAG 語料庫的顯示名稱。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
CORPUS_DISPLAY_NAME=CORPUS_DISPLAY_NAME

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora \
-d '{
      "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
      "vector_db_config": {
        "ragManagedDb": {
          "knn": {}
        }
      }
    }'
```

> [!WARNING]
> **Preview**
>
> Some of the RAG features are Preview offerings, subject to the "Pre-GA Offerings Terms"
> of the [Google Cloud Service Specific
> Terms](https://cloud.google.com/terms/service-terms). Pre-GA products and features are available "as-is" and may have limited support, and
> changes to Pre-GA products and features may not be compatible with other Pre-GA versions. For
> more information, see the [launch stage descriptions](https://cloud.google.com/products#product-launch-stages).
>
> By using the Gemini API on Gemini Enterprise Agent Platform, you agree to the Generative AI Preview
> [terms and conditions](https://cloud.google.com/trustedtester/aitos)(Preview
> Terms).
>
> <br />
>
### 使用 ANN `RagManagedDb` 建立 RAG 語料庫

為了提供 ANN 功能，`RagManagedDb` 使用樹狀結構來分割資料，讓搜尋更快速。為了達到最佳的召回率與延遲，這棵樹的結構應透過實驗調整，以符合您的資料規模與分布。`RagManagedDb` 讓您可以設定樹的 `tree_depth` 與 `leaf_count`。

`tree_depth` 決定樹的層數或層級。請遵循以下準則：

- 如果 RAG 語料庫中約有 10,000 個 RAG 檔案，請將值設為 2。
- 如果 RAG 檔案比這個數量更多，請設為 3。
- 如果未指定 `tree_depth`，RAG Engine 會為此參數指派預設值 2。

`leaf_count` 決定樹狀結構中的葉節點數量。每個葉節點包含一組密切相關的向量及其對應的質心。請遵循以下準則：

- 建議值為 `10 * sqrt(num of RAG files in your RAG corpus)`。
- 如果未指定，RAG Engine 會為此參數指派*預設值 500*。

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION
DISPLAY_NAME = YOUR_RAG_CORPUS_DISPLAY_NAME
TREE_DEPTH = YOUR_TREE_DEPTH # Optional: Acceptable values are 2 or 3. Default is 2.
LEAF_COUNT = YOUR_LEAF_COUNT # Optional: Default is 500.

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

ann_config = rag.ANN(tree_depth=TREE_DEPTH, leaf_count=LEAF_COUNT)
vector_db = rag.RagManagedDb(retrieval_strategy=ann_config)
rag_corpus = rag.create_corpus(
    display_name=DISPLAY_NAME, backend_config=rag.RagVectorDbConfig(vector_db=vector_db))
```

### REST

請替換以下變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的地區。
- **<var translate="no">CORPUS_DISPLAY_NAME</var>**：RAG 語料庫的顯示名稱。
- **<var translate="no">TREE_DEPTH</var>**：您的樹深度。
- **<var translate="no">LEAF_COUNT</var>**：您的葉節點數量。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
CORPUS_DISPLAY_NAME=CORPUS_DISPLAY_NAME
TREE_DEPTH=TREE_DEPTH
LEAF_COUNT=LEAF_COUNT

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora \
-d '{
      "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
      "vector_db_config": {
        "ragManagedDb": {
          "ann": {
            "tree_depth": '"${TREE_DEPTH}"',
            "leaf_count": '"${LEAF_COUNT}"'
          }
        }
      }
    }'
```

> [!WARNING]
> **Preview**
>
> Some of the RAG features are Preview offerings, subject to the "Pre-GA Offerings Terms"
> of the [Google Cloud Service Specific
> Terms](https://cloud.google.com/terms/service-terms). Pre-GA products and features are available "as-is" and may have limited support, and
> changes to Pre-GA products and features may not be compatible with other Pre-GA versions. For
> more information, see the [launch stage descriptions](https://cloud.google.com/products#product-launch-stages).
>
> By using the Gemini API on Gemini Enterprise Agent Platform, you agree to the Generative AI Preview
> [terms and conditions](https://cloud.google.com/trustedtester/aitos)(Preview
> Terms).
>
> <br />
>
### 將資料匯入 ANN `RagManagedDb`

您可以使用 `ImportRagFiles` API 或 `UploadRagFile` API，將資料匯入 ANN `RagManagedDb`。不過，與 KNN 檢索策略不同，ANN 方法需要至少重建一次底層的樹狀索引；在匯入大量資料後也可選擇重建，以獲得最佳召回率。如要讓 RAG Engine 重建 ANN 索引，請在 `ImportRagFiles` API 請求中將 `rebuild_ann_index` 設為 true。

以下幾點很重要：

1. 在查詢 RAG 語料庫之前，必須至少重建一次 ANN 索引。
2. 每個專案在每個位置僅支援一個並行的索引重建作業。

如要將本機檔案上傳到 RAG 語料庫，請參閱[上傳 RAG 檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload)。如要將資料匯入 RAG 語料庫並觸發 ANN 索引重建，請參閱下列程式碼範例，其中示範如何從 Cloud Storage 匯入。如要瞭解支援的資料來源，請參閱 [RAG 支援的資料來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-data-ingestion#supported-data-sources)。

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION
CORPUS_ID = YOUR_CORPUS_ID
PATHS = ["gs://my_bucket/my_files_dir"]
REBUILD_ANN_INDEX = REBUILD_ANN_INDEX # Choose true or false.

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

corpus_name = f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/{CORPUS_ID}"
# This is a non blocking call.
response = await rag.import_files_async(
    corpus_name=corpus_name,
    paths=PATHS,
    rebuild_ann_index=REBUILD_ANN_INDEX
)

# Wait for the import to complete.
await response.result()
```

### REST

```bash
GCS_URI=GCS_URI
REBUILD_ANN_INDEX=<true/false>

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${CORPUS_ID}/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": '\""${GCS_URI}"\"',
      },
    "rebuild_ann_index": '${REBUILD_ANN_INDEX}'
  }
}'
```

## 管理加密

RAG Engine 提供完善的選項，讓您管理靜態資料的加密方式。根據預設，`RagManagedDb` 中的所有使用者資料都使用 Google 擁有並代管的加密金鑰加密，這是預設設定。此預設設定讓您無需任何特定設定，即可確保資料安全。

如果您需要更充分地掌控加密所用的金鑰，RAG Engine 支援客戶代管加密金鑰（CMEK）。使用 CMEK 時，您可以使用在 Cloud Key Management Service（Cloud KMS）中管理的加密金鑰，來保護 RAG 語料庫資料。

如需 RAG 語料庫的 CMEK 限制資訊，請參閱 [Gemini Enterprise Agent Platform 上 RAG Engine 的 CMEK 限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-supports-cmek#cmek-limitations)。

### 設定 Cloud KMS 金鑰並授予權限

在建立以 CMEK 加密的 RAG 語料庫之前，您必須先在 Cloud KMS 中設定加密金鑰，並授予 RAG Engine 服務帳戶使用此金鑰所需的權限。

#### 必要條件

執行以下設定步驟前，請確認您的使用者帳戶在您打算建立 Cloud KMS 金鑰與 RAG 語料庫的 Google Cloud 專案中，擁有適當的 Identity and Access Management（IAM）權限。一般來說，需要 Cloud KMS Admin（`roles/cloudkms.admin`）之類的角色。

#### 啟用 API

如要啟用 Cloud Key Management Service API，請執行下列步驟：

1. 前往 Google Cloud 控制台。
2. 選取您要管理金鑰並建立 RAG 語料庫的專案。
3. 在搜尋列中輸入「Key Management」，然後選取「Key Management」服務。
4. 如果 API 尚未啟用，請按一下 **Enable**。您可能需要等待幾分鐘，API 才會完整佈建。

#### 建立 Cloud KMS 金鑰環與金鑰

如要建立金鑰環，請執行下列步驟：

1. 在 **Key Management** 區段中，按一下 **Create Key Ring**。

   輸入以下資訊：
   - **金鑰環名稱**：為金鑰環輸入不重複的名稱，例如 rag-engine-cmek-keys。
   - **位置類型**：選取「區域」。使用 CMEK 加密 RAG 語料庫時，Cloud KMS 金鑰環必須與您使用的 RAG Engine 端點位於同一區域。
   - **位置**：選擇所選的區域，例如 `us-central1`。此區域最好與 RAG Engine 資源所在的區域相同。
2. 按一下 **Create**。

如要在金鑰環中建立金鑰，請執行下列步驟：

1. 金鑰環建立後，系統會提示您建立金鑰；您也可以前往 **Create Key**。

   輸入以下資訊：
   - **金鑰名稱**：為金鑰輸入不重複的名稱，例如 `my-rag-corpus-key`。
   - **保護層級**：選擇保護層級（*Software* 或 *HSM*）。如果您需要硬體支援的金鑰，請選取 *HSM*。
   - **用途**：選取 *Symmetric encrypt/decrypt*。這是 CMEK 的必要設定。
   - **金鑰材料來源**：選取 *Generated key*。
   - **輪替週期**：選用。建議設定。請依照貴組織的安全政策設定金鑰輪替排程，例如每 90 天。
2. 按一下 **Create**。

如要複製金鑰資源名稱，請執行下列步驟：

1. 金鑰建立後，前往其詳細資料頁面。

2. 找到資源名稱。格式為
   `projects/YOUR_PROJECT_ID/locations/YOUR_REGION/keyRings/YOUR_KEY_RING_NAME/cryptoKeys/YOUR_KEY_NAME/cryptoKeyVersions/1`。

   > [!IMPORTANT]
   > **重要：** RAG 語料庫的 `EncryptionSpec` 必須使用不含版本號的金鑰資源名稱。

3. 複製資源名稱，並移除 `/cryptoKeyVersions/VERSION_NUMBER` 部分。格式正確的資源名稱為
   `projects/YOUR_PROJECT_ID/locations/YOUR_REGION/keyRings/YOUR_KEY_RING_NAME/cryptoKeys/YOUR_KEY_NAME`。

#### 將權限授予 RAG Engine 服務代理程式

為了讓 RAG Engine 使用您的 Cloud KMS 金鑰加密與解密資料，其服務代理程式需要在該特定金鑰上擁有適當的權限。

如要找出您的 RAG Engine 服務代理程式，請執行下列步驟：

1. 在 Google Cloud 控制台中，前往您專案的 **IAM & Admin > IAM** 頁面。

2. 在 Identity and Access Management 頁面上，啟用 **Include Google-provided role grants** 核取方塊。

3. 在主體清單的篩選器或搜尋列中，搜尋 RAG Engine 服務代理程式。其格式為
   `service-YOUR_PROJECT_NUMBER@gcp-sa-vertex-rag.iam.gserviceaccount.com`。

   將 <var translate="no">YOUR_PROJECT_NUMBER</var> 替換為您的 Google Cloud 專案編號。

如果您的 RAG Engine 服務代理程式尚未出現，請執行下列步驟來觸發服務代理程式的建立：

1. [啟用 Resource Manager API](https://console.cloud.google.com/apis/enableflow?apiid=cloudresourcemanager.googleapis.com)。

2. 在 Cloud Shell 或命令列中執行這個指令：

   ```bash
   gcloud beta services identity create --service=aiplatform.googleapis.com \
       --projects=PROJECT_ID
   ```

   或者，傳送 REST API 呼叫：

   ```bash
   curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json; charset=utf-8" -d "" "https://serviceusage.googleapis.com/v1beta1/projects/PROJECT_ID/services/aiplatform.googleapis.com:generateServiceIdentity"
   ```
3. 確認 RAG Engine 服務代理程式已建立。

如要授予 Cloud KMS 金鑰的權限，請執行下列步驟：

1. 回到 Google Cloud 控制台中的 Cloud KMS 服務。

2. 選取包含您所建立金鑰的金鑰環。

3. 選取您建立的特定金鑰。

4. 在金鑰的詳細資料頁面中，前往 **Permissions** 分頁。

5. 按一下 **Add Principal**。

6. 在 **New principals** 欄位中，輸入 RAG Engine 服務代理程式的電子郵件地址。

7. 在 **Select a role** 下拉式選單中，選取 Cloud KMS CryptoKey Encrypter/Decrypter 角色（`roles/cloudkms.cryptoKeyEncrypterDecrypter`）。此角色授予服務代理程式使用金鑰執行加密與解密作業所需的權限。

8. 按一下 **Save**。

### 建立使用客戶代管加密的 RAG 語料庫

以下程式碼範例示範如何建立以客戶代管加密金鑰（CMEK）加密的 RAG 語料庫。

請替換下列程式碼範例中的變數：

### Python

```python
import vertexai
from google.cloud import aiplatform
from vertexai import rag
from google.cloud.aiplatform_v1.types.encryption_spec import EncryptionSpec

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION
DISPLAY_NAME = YOUR_RAG_CORPUS_DISPLAY_NAME
KMS_KEY_NAME = YOUR_KMS_KEY_NAME

vertexai.init(project=PROJECT_ID)

rag_corpus = rag.create_corpus(display_name=DISPLAY_NAME, encryption_spec=EncryptionSpec(kms_key_name=KMS_KEY_NAME))
```

### REST

```bash
PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION
DISPLAY_NAME = YOUR_RAG_CORPUS_DISPLAY_NAME
KMS_KEY_NAME = YOUR_KMS_KEY_NAME

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora \
-d '{
      "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
      "encryption_spec" : {
        "kms_key_name" : '\""${KMS_KEY_NAME}"\"'
      }
    }'
```

### 配額

當您在 Gemini Enterprise Agent Platform 服務（例如 Gemini Enterprise Agent Platform 上的 RAG Engine）中使用 CMEK 時，每個專案在每個區域可使用的不重複 Cloud KMS 金鑰數量有配額限制。此配額以指標 `aiplatform.googleapis.com/in_use_customer_managed_encryption_keys` 追蹤。

每當您在某個專案與區域中使用一把新的不重複 Cloud KMS 金鑰建立資源（例如 RAG 語料庫）時，該 Cloud KMS 金鑰就會消耗一個單位的此配額。即使使用該金鑰的資源被刪除，此配額單位也不會釋出。

如果您需要的不重複金鑰數量超過目前上限，必須針對所選區域，為 `aiplatform.googleapis.com/in_use_customer_managed_encryption_keys` 申請提高配額。

如需如何申請提高配額的詳細資訊，請參閱[在 Google Cloud 控制台中查看及編輯配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas#view-and-edit-the-quotas-in-the-dynamic_data.site_values.cloud_name_short-console)。

## 後續步驟

- 如要進一步瞭解 RagManagedDb，請參閱[部署模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/deployment-modes.md.txt)。
- 如要從 Google Drive 或 Cloud Storage 匯入檔案與資料夾，請參閱 [Import RAG files 範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/import)。
- 如要列出 RAG 檔案，請參閱 [List RAG files 範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/list)。
