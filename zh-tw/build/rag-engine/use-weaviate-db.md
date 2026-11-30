---
title: "使用 Weaviate DB"
original_title: "Use Weaviate DB"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db"
lastmod: "2026-11-20T00:25:09+00:00"
---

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
Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與 CMEK。不支援資料落地（data residency）與 AXT 安全控制。

> [!NOTE]
> 如需查看 Gemini Enterprise Agent Platform 上的 RAG Engine 搭配 Weaviate 的範例，請在下列任一環境中執行「RAG Engine with Weaviate」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_weaviate.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Frag-engine%2Frag_engine_weaviate.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/rag-engine/rag_engine_weaviate.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_weaviate.ipynb)

本頁說明如何將 RAG Engine 語料庫連接到您的 [Weaviate](https://weaviate.io/) 資料庫。

您也可以搭配這本筆記本一起操作：[RAG Engine with Weaviate](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_weaviate.ipynb)。

您可以將 Weaviate 資料庫執行個體（開放原始碼資料庫）與 RAG Engine 搭配使用，進行索引與向量相似度搜尋。相似度搜尋是一種找出與您所尋找文字相似的文字片段的方法，需要使用[嵌入模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models)。嵌入模型會為每個被比較的文字片段產生向量資料。相似度搜尋用於檢索語意上下文，供[接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)使用，讓 LLM 回傳最準確的內容。

使用 RAG Engine，您可以繼續使用完全代管的向量資料庫執行個體，佈建工作由您負責。RAG Engine 使用向量資料庫進行儲存、索引管理與搜尋。

## 注意事項

使用 Weaviate 資料庫之前，請考量以下步驟：

1. 您必須建立、設定並部署 Weaviate 資料庫執行個體與集合。請依照[建立 Weaviate 集合](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db#create-collection)中的說明，依您的結構定義建立集合。
2. 您必須提供 Weaviate API 金鑰，讓 RAG Engine 能與 Weaviate 資料庫互動。RAG Engine 支援以 API 金鑰為基礎的 `AuthN` 與 `AuthZ`，可連接到您的 Weaviate 資料庫，並支援 HTTPS 連線。
3. RAG Engine 不會儲存與管理您的 Weaviate API 金鑰。您必須自行執行下列事項：
   1. 將金鑰儲存在 Google Cloud Secret Manager 中。
   2. 授予專案服務帳戶存取密鑰的權限。
   3. 將密鑰的資源名稱提供給 RAG Engine 存取。
   4. 當您與 Weaviate 資料庫互動時，RAG Engine 會使用您的服務帳戶存取密鑰資源。
4. RAG Engine 語料庫與 Weaviate 集合是一對一對應。RAG 檔案儲存在 Weaviate 資料庫集合中。呼叫 `CreateRagCorpus` API 或 `UpdateRagCorpus` API 時，RAG 語料庫會與資料庫集合建立關聯。
5. 除了以稠密嵌入為基礎的語意搜尋外，透過 Weaviate 資料庫，RAG Engine 也支援[混合搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db.md.txt#hybrid-search)。您也可以在混合搜尋中調整稠密與稀疏向量相似度之間的權重。

## 佈建 Weaviate 資料庫

將 Weaviate 資料庫與 RAG Engine 搭配使用之前，您必須執行下列事項：

1. 設定並部署 Weaviate 資料庫執行個體。
2. 準備 HTTPS 端點。
3. 建立 Weaviate 集合。
4. 使用 API 金鑰，透過 `AuthN` 與 `AuthZ` 佈建 Weaviate。
5. 佈建 RAG Engine 服務帳戶。

### 設定並部署 Weaviate 資料庫執行個體

您必須遵循 [Weaviate 官方指南快速入門](https://weaviate.io/developers/weaviate/quickstart)。不過，您也可以使用 [Google Cloud Marketplace 指南](https://weaviate.io/developers/weaviate/installation/gc-marketplace)（選用）。

只要 Weaviate 端點可供存取，以便在專案中設定與部署，您可以將 Weaviate 執行個體架設在任何地方。之後您就能完整管理 Weaviate 資料庫執行個體。

由於 RAG Engine 不參與 Weaviate 資料庫執行個體生命週期的任何階段，因此授予 RAG Engine 權限、讓它能在您的 Weaviate 資料庫中儲存與搜尋資料，是您的責任。確保資料庫中的資料可供 RAG Engine 使用，也是您的責任。例如，如果您變更了資料，RAG Engine 不對因這些變更造成的任何非預期行為負責。

### 準備 HTTPS 端點

佈建 Weaviate 時，請確保建立 HTTPS 端點。雖然 HTTP 連線也受支援，但我們建議 RAG Engine 與 Weaviate 資料庫之間的流量使用 HTTPS 連線。

### 建立 Weaviate 集合

由於 RAG Engine 語料庫與 Weaviate 集合是一對一對應，您必須先在 Weaviate 資料庫中建立集合，再將集合與 RAG Engine 語料庫建立關聯。這個一次性的關聯是在您呼叫 `CreateRagCorpus` API 或 `UpdateRagCorpus` API 時建立。

在 Weaviate 中建立集合時，必須使用以下結構定義：

| 屬性名稱 | 資料類型 |
|---|---|
| `fileId` | `text` |
| `corpusId` | `text` |
| `chunkId` | `text` |
| `chunkDataType` | `text` |
| `chunkData` | `text` |
| `fileOriginalUri` | `text` |

### 使用 API 金鑰，透過 `AuthN` 與 `AuthZ` 佈建 Weaviate

佈建 Weaviate API 金鑰包含以下步驟：

1. 建立 Weaviate API 金鑰。
2. 使用 Weaviate API 金鑰設定 Weaviate。
3. 將 Weaviate API 金鑰儲存在 Secret Manager 中。

#### 建立 API 金鑰

RAG Engine 只能使用您的 API 金鑰進行驗證與授權，來連接到 Weaviate 資料庫執行個體。您必須遵循 [Weaviate 官方驗證指南](https://weaviate.io/developers/weaviate/configuration/authentication#api-key)，在 Weaviate 資料庫執行個體中設定以 API 金鑰為基礎的驗證。

如果建立 Weaviate API 金鑰需要來自 RAG Engine 的身分資訊來建立關聯，您必須先建立第一個語料庫，並使用 RAG Engine 服務帳戶作為身分。

#### 將 API 金鑰儲存在 Secret Manager 中

API 金鑰含有敏感個人可識別資訊（SPII），受法律要求約束。如果 SPII 資料外洩或遭濫用，個人可能面臨重大風險或傷害。為了在使用 RAG Engine 時將個人風險降到最低，請勿自行儲存與管理 API 金鑰，並避免分享未加密的 API 金鑰。

如要保護 SPII，請執行下列事項：

1. 將 API 金鑰儲存在 Secret Manager 中。
2. 授予 RAG Engine 服務帳戶存取密鑰的權限，並在密鑰資源層級管理存取控制。
   1. 前往[專案的權限](https://console.cloud.google.com/iam-admin/iam)。
   2. 啟用 **Include Google-provided role grants** 選項。
   3. 找到服務帳戶，其格式為 `service-{project number}@gcp-sa-vertex-rag.iam.gserviceaccount.com`

   4. 編輯服務帳戶的主體。
   5. 為服務帳戶加入 **Secret Manager Secret Accessor** 角色。
3. 在建立或更新 RAG 語料庫時，將密鑰資源名稱傳給 RAG Engine，並儲存該密鑰資源名稱。

當您向 Weaviate 資料庫執行個體發出 API 請求時，RAG Engine 會使用各個服務帳戶，從您專案的 Secret Manager 中讀取與密鑰資源對應的 API 金鑰。

### 佈建 RAG Engine 服務帳戶

當您在專案中建立第一個資源時，RAG Engine 會建立一個專屬的服務帳戶。您可以從專案的 [IAM 頁面](https://console.cloud.google.com/iam-admin/iam)找到服務帳戶。服務帳戶的格式如下：

`service-{project number}@gcp-sa-vertex-rag.iam.gserviceaccount.com`

例如 `service-123456789@gcp-sa-vertex-rag.iam.gserviceaccount.com`。

與 Weaviate 資料庫整合時，服務帳戶會用於以下情境：

- 您可以使用服務帳戶產生 Weaviate API 金鑰以進行驗證。在某些情況下，產生 API 金鑰不需要任何使用者資訊，也就是說產生 API 金鑰時不需要服務帳戶。
- 您可以將服務帳戶與 Weaviate 資料庫中的 API 金鑰綁定，以設定驗證（`AuthN`）與授權（`AuthZ`）。不過，服務帳戶並非必要。
- 您可以將 API 金鑰儲存在專案的 Secret Manager 中，並授予服務帳戶這些密鑰資源的權限。
- RAG Engine 使用服務帳戶，從您專案的 Secret Manager 存取 API 金鑰。

## 設定 Google Cloud 控制台環境

#### 按一下瞭解如何設定環境

選取下列其中一個分頁，瞭解如何設定環境：

### Python

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段會啟動並顯示命令列提示。Cloud Shell 是已安裝 Google Cloud CLI 的 shell 環境，且已為您目前的專案設定好相關值。工作階段初始化可能需要幾秒鐘。

   > [!NOTE]
   > **注意：** 如果您熟悉 Google AI Studio 中的 Gemini API，請注意 Agent Platform 的 Gemini API 使用 Identity and Access Management 管理存取，而非 API 金鑰。

2.

   如果您使用本機 shell，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要這麼做。


   如果傳回驗證錯誤，且您使用的是外部身分提供者（IdP），請確認您已[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
3. 執行下列指令，安裝或更新 Agent Platform SDK for Python：

   ```
   pip3 install --upgrade "google-cloud-aiplatform>=1.38"
       
   ```

### Node.js

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段會啟動並顯示命令列提示。Cloud Shell 是已安裝 Google Cloud CLI 的 shell 環境，且已為您目前的專案設定好相關值。工作階段初始化可能需要幾秒鐘。

   > [!NOTE]
   > **注意：** 如果您熟悉 Google AI Studio 中的 Gemini API，請注意 Agent Platform 的 Gemini API 使用 Identity and Access Management 管理存取，而非 API 金鑰。

2.

   如果您使用本機 shell，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要這麼做。


   如果傳回驗證錯誤，且您使用的是外部身分提供者（IdP），請確認您已[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
3. 執行下列指令，安裝或更新 Agent Platform SDK for Node.js：

   ```
   npm install @google-cloud/vertexai
       
   ```

### Java

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段會啟動並顯示命令列提示。Cloud Shell 是已安裝 Google Cloud CLI 的 shell 環境，且已為您目前的專案設定好相關值。工作階段初始化可能需要幾秒鐘。

   > [!NOTE]
   > **注意：** 如果您熟悉 Google AI Studio 中的 Gemini API，請注意 Agent Platform 的 Gemini API 使用 Identity and Access Management 管理存取，而非 API 金鑰。

2.

   如果您使用本機 shell，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要這麼做。


   如果傳回驗證錯誤，且您使用的是外部身分提供者（IdP），請確認您已[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
3.
   如要將 `google-cloud-vertexai` 加入為依附元件，請為您的環境加入適當的程式碼：

   ### Maven with BOM

   將下列 HTML 加入您的 `pom.xml`：

   ```
   <dependencyManagement>
     <dependencies>
       <dependency>
         <groupId>com.google.cloud</groupId>
         <artifactId>libraries-bom</artifactId>
         <version>26.32.0</version>
         <type>pom</type>
         <scope>import</scope>
       </dependency>
     </dependencies>
   </dependencyManagement>
   <dependencies>
     <dependency>
       <groupId>com.google.cloud</groupId>
       <artifactId>google-cloud-vertexai</artifactId>
     </dependency>
   </dependencies>
               
   ```

   ### Maven without BOM

   將下列 HTML 加入您的 `pom.xml`：

   ```
   <dependency>
     <groupId>com.google.cloud</groupId>
     <artifactId>google-cloud-vertexai</artifactId>
     <version>0.4.0</version>
   </dependency>
               
   ```

   ### Gradle without BOM

   將下列內容加入您的 `build.gradle`

   ```
   implementation 'com.google.cloud:google-cloud-vertexai:0.4.0'
   ```

### Go

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段會啟動並顯示命令列提示。Cloud Shell 是已安裝 Google Cloud CLI 的 shell 環境，且已為您目前的專案設定好相關值。工作階段初始化可能需要幾秒鐘。

   > [!NOTE]
   > **注意：** 如果您熟悉 Google AI Studio 中的 Gemini API，請注意 Agent Platform 的 Gemini API 使用 Identity and Access Management 管理存取，而非 API 金鑰。

2.

   如果您使用本機 shell，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要這麼做。


   如果傳回驗證錯誤，且您使用的是外部身分提供者（IdP），請確認您已[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
3. 查看可用的 Agent Platform API Go 套件，判斷哪個套件最符合專案需求：

   - 套件
     [**cloud.google.com/go/vertexai**](https://pkg.go.dev/cloud.google.com/go/vertexai)
     （**建議**）

     `vertexai` 是人工撰寫的套件，提供常用能力與功能的存取。

     對於大多數使用 Agent Platform API 開發的開發人員，建議以此套件作為起點。如需此套件尚未涵蓋的能力與功能，請改用自動產生的 `aiplatform`。
   - 套件
     [**cloud.google.com/go/aiplatform**](https://pkg.go.dev/cloud.google.com/go/aiplatform)

     `aiplatform` 是自動產生的套件。

     此套件適用於需要存取人工撰寫的 `vertexai` 套件尚未提供的 Agent Platform API 能力與功能的專案。
4. 依專案需求，執行下列其中一個指令，安裝所需的 Go 套件：

   ```
   # Human authored package. Recommended for most developers.
   go get cloud.google.com/go/vertexai
       

   # Auto-generated package.
   go get cloud.google.com/go/aiplatform
       
   ```

### C#

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段會啟動並顯示命令列提示。Cloud Shell 是已安裝 Google Cloud CLI 的 shell 環境，且已為您目前的專案設定好相關值。工作階段初始化可能需要幾秒鐘。

   > [!NOTE]
   > **注意：** 如果您熟悉 Google AI Studio 中的 Gemini API，請注意 Agent Platform 的 Gemini API 使用 Identity and Access Management 管理存取，而非 API 金鑰。

2.

   如果您使用本機 shell，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要這麼做。


   如果傳回驗證錯誤，且您使用的是外部身分提供者（IdP），請確認您已[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

### REST

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段會啟動並顯示命令列提示。Cloud Shell 是已安裝 Google Cloud CLI 的 shell 環境，且已為您目前的專案設定好相關值。工作階段初始化可能需要幾秒鐘。

   > [!NOTE]
   > **注意：** 如果您熟悉 Google AI Studio 中的 Gemini API，請注意 Agent Platform 的 Gemini API 使用 Identity and Access Management 管理存取，而非 API 金鑰。

2. 輸入下列內容來設定環境變數。將 <var translate="no">`PROJECT_ID`</var> 替換為您的 Google Cloud 專案 ID。

   ```
   MODEL_ID="gemini-3.5-flash"
   PROJECT_ID="PROJECT_ID"
       
   ```
3. 佈建端點：

   ```
   gcloud beta services identity create --service=aiplatform.googleapis.com --project=${PROJECT_ID}
       
   ```
4. 選用：如果您使用 Cloud Shell，且系統要求您授權 Cloud Shell，請按一下 **Authorize**。

## 準備 RAG 語料庫

如要從 Weaviate 資料庫存取資料，RAG Engine 必須能存取 RAG 語料庫。本節提供建立單一 RAG 語料庫與額外 RAG 語料庫的步驟。

### 使用 `CreateRagCorpus` 與 `UpdateRagCorpus` API

呼叫 `CreateRagCorpus` 與 `UpdateRagCorpus` API 時，您必須指定下列欄位：

- **`rag_vector_db_config.weaviate`**：呼叫 `CreateRagCorpus` API 後，向量資料庫設定即被選定。向量資料庫設定包含所有設定欄位。如果未設定 `rag_vector_db_config.weaviate` 欄位，則預設設定 `rag_vector_db_config.rag_managed_db`。
- **`weaviate.http_endpoint`**：在佈建 Weaviate 資料庫執行個體時建立的 HTTPS 或 HTTP Weaviate 端點。
- **`weaviate.collection_name`**：在佈建 Weaviate 執行個體時建立的集合名稱。名稱必須以大寫字母開頭。
- **`api_auth.api_key_config`**：此設定指定使用 API 金鑰來授權您存取向量資料庫。
- **`api_key_config.api_key_secret_version`**：儲存在 Secret Manager 中的密鑰資源名稱，其中包含您的 Weaviate API 金鑰。

您可以建立 RAG 語料庫，並將其與資料庫執行個體中的 Weaviate 集合建立關聯。不過，您可能需要服務帳戶來產生 API 金鑰並設定 Weaviate 資料庫執行個體。建立第一個 RAG 語料庫時，服務帳戶會隨之產生。建立第一個 RAG 語料庫之後，Weaviate 資料庫與 API 金鑰之間的關聯可能還沒準備好用於建立另一個 RAG 語料庫。

萬一您的資料庫與金鑰還沒準備好與 RAG 語料庫建立關聯，請對 RAG 語料庫執行下列事項：

1. 在 `rag_vector_db_config` 中設定 `weaviate` 欄位。

   - 您無法變更已關聯的向量資料庫。
   - 將 `http_endpoint` 與 `collection_name` 兩個欄位都留空。這兩個欄位日後可以更新。
2. 如果您的 API 金鑰尚未儲存在 Secret Manager 中，可以將 `api_auth` 欄位留空。呼叫 `UpdateRagCorpus` API 時，您可以更新 `api_auth` 欄位。Weaviate 要求執行下列事項：

   1. 在 `api_auth` 欄位中設定 `api_key_config`。
   2. 在 Secret Manager 中設定 Weaviate API 金鑰的 `api_key_secret_version`。`api_key_secret_version` 欄位使用以下格式：

      `projects/{project}/secrets/{secret}/versions/{version}`
3. 如果您指定了只能設定一次的欄位（例如 `http_endpoint` 或 `collection_name`），除非刪除 RAG 語料庫並重新建立，否則無法變更。其他欄位（例如 API 金鑰欄位 `api_key_secret_version`）則可以更新。

4. 呼叫 `UpdateRagCorpus` 時，您可以設定 `vector_db` 欄位。`vector_db` 應由您的 `CreateRagCorpus` API 呼叫設為 `weaviate`。否則，系統會選擇 **RAG Managed Database** 選項，這是預設值。呼叫 `UpdateRagCorpus` API 時無法變更此選項。呼叫 `UpdateRagCorpus` 且 `vector_db` 欄位僅部分設定時，您可以更新標示為 *Changeable*（也稱為 *mutable*）的欄位。

下表列出程式碼中使用的 `WeaviateConfig` 可變與不可變欄位。

| 欄位名稱 | 可變或不可變 |
|---|---|
| `http_endpoint` | 設定後不可變 |
| `collection_name` | 設定後不可變 |
| `api_key_authentication` | 可變 |

### 建立第一個 RAG 語料庫

當 RAG Engine 服務帳戶不存在時，請執行下列事項：

1. 在 RAG Engine 中以空的 Weaviate 設定建立 RAG 語料庫，這會啟動 RAG Engine 佈建以建立服務帳戶。
2. 為 RAG Engine 服務帳戶選擇符合以下格式的名稱：

   `service-{project number}@gcp-sa-vertex-rag.iam.gserviceaccount.com`

   例如 `service-123456789@gcp-sa-vertex-rag.iam.gserviceaccount.com`。
3. 使用服務帳戶，存取儲存在專案 Secret Manager 中、含有 Weaviate API 金鑰的密鑰。
4. 在 Weaviate 佈建完成後，取得下列資訊：
   - 您的 Weaviate HTTPS 或 HTTP 端點。
   - 您的 Weaviate 集合名稱。
5. 呼叫 `CreateRagCorpus` API，以空的 Weaviate 設定建立 RAG 語料庫，並呼叫 `UpdateRagCorpus` API，以下列資訊更新 RAG 語料庫：
   - 您的 Weaviate HTTPS 或 HTTP 端點。
   - 您的 Weaviate 集合名稱。
   - API 金鑰資源名稱。

### 建立另一個 RAG 語料庫

當 RAG Engine 服務帳戶已存在時，請執行下列事項：

1. 從[專案的權限](https://console.cloud.google.com/iam-admin/iam)取得 RAG Engine 服務帳戶。
2. 啟用「Include Google-provided role grants」選項
3. 為 RAG Engine 服務帳戶選擇符合以下格式的名稱：

   `service-{project number}@gcp-sa-vertex-rag.iam.gserviceaccount.com`
4. 使用服務帳戶，存取儲存在專案 Secret Manager 中、含有 Weaviate API 金鑰的密鑰。
5. 在 Weaviate 佈建期間，取得下列資訊：
   - Weaviate HTTPS 或 HTTP 端點。
   - 您的 Weaviate 集合名稱。
6. 在 RAG Engine 中建立 RAG 語料庫，並以下列其中一種方式與 Weaviate 集合連線：
   1. 呼叫 `CreateRagCorpus` API，以填妥的 Weaviate 設定建立 RAG 語料庫，這是偏好的選項。
   2. 呼叫 `CreateRagCorpus` API，以空的 Weaviate 設定建立 RAG 語料庫，並呼叫 `UpdateRagCorpus` API，以下列資訊更新 RAG 語料庫：
      - Weaviate 資料庫 HTTP 端點
      - Weaviate 集合名稱
      - API 金鑰

## 範例

本節提供範例程式碼，示範如何設定 Weaviate 資料庫、Secret Manager、RAG 語料庫與 RAG 檔案。另外也提供範例程式碼，示範如何匯入檔案、檢索上下文、產生內容，以及刪除 RAG 語料庫與 RAG 檔案。

如要使用 Model Garden RAG API 筆記本，請參閱[搭配 Llama 3 使用 Weaviate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db.md.txt#use-weaviate-with-llama3)。

### 設定 Weaviate 資料庫

以下程式碼範例示範如何設定 Weaviate 資料與 Secret Manager。

### REST

```bash
# TODO(developer): Update the variables.
# The HTTPS/HTTP Weaviate endpoint you created during provisioning.
HTTP_ENDPOINT_NAME="https://your.weaviate.endpoint.com"

# Your Weaviate API Key.
WEAVIATE_API_KEY="example-api-key"

# Select your Weaviate collection name, which roughly corresponds to a Agent Platform Knowledge Engine Corpus.
# For example, "MyCollectionName"
# Note that the first letter needs to be capitalized.
# Otherwise, Weavaite will capitalize it for you.
WEAVIATE_COLLECTION_NAME="MyCollectionName"

# Create a collection in Weaviate which includes the required schema fields shown below.
echo '{
  "class": "'${WEAVIATE_COLLECTION_NAME}'",
  "properties": [
    { "name": "fileId", "dataType": [ "string" ] },
    { "name": "corpusId", "dataType": [ "string" ] },
    { "name": "chunkId", "dataType": [ "string" ] },
    { "name": "chunkDataType", "dataType": [ "string" ] },
    { "name": "chunkData", "dataType": [ "string" ] },
    { "name": "fileOriginalUri", "dataType": [ "string" ] }
  ]
}' | curl \
    -X POST \
    -H 'Content-Type: application/json' \
    -H "Authorization: Bearer "${WEAVIATE_API_KEY} \
    -d @- \
    ${HTTP_ENDPOINT_NAME}/v1/schema
```

### 設定 Secret Manager

如要設定 Secret Manager，您必須啟用 Secret Manager 並設定權限。

#### 建立密鑰

如要啟用 Secret Manager，請執行下列事項：

### Console

1. 前往 **Secret Manager** 頁面。

   [前往 Secret Manager](https://console.cloud.google.com/security/secret-manager)

   <br />

2. 按一下 **+ Create Secret**。

3. 輸入密鑰的 **Name**。密鑰名稱只能包含英文字母（A-Z）、數字（0-9）、破折號（-）與底線（_）。

4. 指定下列欄位為選用：

   1. 如要上傳含有密鑰的檔案，請按一下 **Browse**。
   2. 閱讀 **Replication policy**。
   3. 如果您想手動管理密鑰的位置，請勾選 **Manually manage locations for this secret**。至少必須選取一個區域。
   4. 選取加密選項。
   5. 如果您想手動設定輪替週期，請勾選 **Set rotation period**。
   6. 如果您想指定接收事件通知的 Publish 或 subscribe 主題，請按一下 **Add topics**。
   7. 根據預設，密鑰永不過期。如果您想設定到期日，請勾選 **Set expiration date**。
   8. 根據預設，密鑰版本會依請求銷毀。如要延遲銷毀密鑰版本，請勾選 **Set duration for delayed destruction**。
   9. 如果您想使用標籤來整理與分類密鑰，請按一下 **+ Add label**。
   10. 如果您想使用註解為密鑰附加非識別性的中繼資料，請按一下 **+ Add annotation**。
5. 按一下 **Create secret**。

### REST

```bash
# Create a secret in SecretManager.
curl "https://secretmanager.googleapis.com/v1/projects/${PROJECT_ID}/secrets?secretId=${SECRET_NAME}" \
    --request "POST" \
    --header "authorization: Bearer $(gcloud auth print-access-token)" \
    --header "content-type: application/json" \
    --data "{\"replication\": {\"automatic\": {}}}"
```

### Python


試用此範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
# Import the Secret Manager client library.
from google.cloud import secretmanager


def create_secret(
    project_id: str, secret_id: str, ttl: Optional[str] = None
) -> secretmanager.Secret:
    """
    Create a new secret with the given name. A secret is a logical wrapper
    around a collection of secret versions. Secret versions hold the actual
    secret material.

     Args:
        project_id (str): The project ID where the secret is to be created.
        secret_id (str): The ID to assign to the new secret. This ID must be unique within the project.
        ttl (Optional[str]): An optional string that specifies the secret's time-to-live in seconds with
                             format (e.g., "900s" for 15 minutes). If specified, the secret
                             versions will be automatically deleted upon reaching the end of the TTL period.

    Returns:
        secretmanager.Secret: An object representing the newly created secret, containing details like the
                              secret's name, replication settings, and optionally its TTL.

    Example:
        # Create a secret with automatic replication and no TTL
        new_secret = create_secret("my-project", "my-new-secret")

        # Create a secret with a TTL of 30 days
        new_secret_with_ttl = create_secret("my-project", "my-timed-secret", "7776000s")
    """

    # Create the Secret Manager client.
    client = secretmanager.SecretManagerServiceClient()

    # Build the resource name of the parent project.
    parent = f"projects/{project_id}"

    # Create the secret.
    response = client.create_secret(
        request={
            "parent": parent,
            "secret_id": secret_id,
            "secret": {"replication": {"automatic": {}}, "ttl": ttl},
        }
    )

    # Print the new secret name.
    print(f"Created secret: {response.name}")
```

<br />

#### 設定權限

您必須將 Secret Manager 權限授予服務帳戶。

### Console

1. 在 Google Cloud 控制台的 **IAM & Admin** 區段中，找到您的服務帳戶帳戶，並按一下鉛筆圖示進行編輯。

2. 在 **Role** 欄位中，選取 **Secret Manager Secret Accessor**。

### Python


試用此範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
def iam_grant_access(
    project_id: str, secret_id: str, member: str
) -> iam_policy_pb2.SetIamPolicyRequest:
    """
    Grant the given member access to a secret.
    """

    # Import the Secret Manager client library.
    from google.cloud import secretmanager

    # Create the Secret Manager client.
    client = secretmanager.SecretManagerServiceClient()

    # Build the resource name of the secret.
    name = client.secret_path(project_id, secret_id)

    # Get the current IAM policy.
    policy = client.get_iam_policy(request={"resource": name})

    # Add the given member with access permissions.
    policy.bindings.add(role="roles/secretmanager.secretAccessor", members=[member])

    # Update the IAM Policy.
    new_policy = client.set_iam_policy(request={"resource": name, "policy": policy})

    # Print data about the secret.
    print(f"Updated IAM policy on {secret_id}")
```

<br />

#### 新增密鑰版本

### REST

```bash
# TODO(developer): Update the variables.
# Select a resource name for your Secret, which contains your API Key.
SECRET_NAME="MyWeaviateApiKeySecret"

# Your Weaviate API Key.
WEAVIATE_API_KEY="example-api-key"
# Encode your WEAVIATE_API_KEY using base 64.
SECRET_DATA=$(echo ${WEAVIATE_API_KEY} | base64)

# Create a new version of your secret which uses SECRET_DATA as payload
curl "https://secretmanager.googleapis.com/v1/projects/${PROJECT_ID}/secrets/${SECRET_NAME}:addVersion" \
    --request "POST" \
    --header "authorization: Bearer $(gcloud auth print-access-token)" \
    --header "content-type: application/json" \
    --data "{\"payload\": {\"data\": \"${SECRET_DATA}\"}}"
```

### Python


試用此範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
from google.cloud import secretmanager
import google_crc32c  # type: ignore


def add_secret_version(
    project_id: str, secret_id: str, payload: str
) -> secretmanager.SecretVersion:
    """
    Add a new secret version to the given secret with the provided payload.
    """

    # Create the Secret Manager client.
    client = secretmanager.SecretManagerServiceClient()

    # Build the resource name of the parent secret.
    parent = client.secret_path(project_id, secret_id)

    # Convert the string payload into a bytes. This step can be omitted if you
    # pass in bytes instead of a str for the payload argument.
    payload_bytes = payload.encode("UTF-8")

    # Calculate payload checksum. Passing a checksum in add-version request
    # is optional.
    crc32c = google_crc32c.Checksum()
    crc32c.update(payload_bytes)

    # Add the secret version.
    response = client.add_secret_version(
        request={
            "parent": parent,
            "payload": {
                "data": payload_bytes,
                "data_crc32c": int(crc32c.hexdigest(), 16),
            },
        }
    )

    # Print the new secret version name.
    print(f"Added secret version: {response.name}")
```

<br />

### 搭配 Llama 3 使用 Weaviate

Model Garden RAG API 筆記本示範如何將 Agent Platform SDK for Python 與 Weaviate 語料庫及 Llama 3 模型搭配使用。如要使用這本筆記本，您必須執行下列事項：

1. [設定 Weaviate 資料庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db.md.txt#example-set-up-weaviate)。

2. [設定 Secret Manager](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db.md.txt#set-up-secret-manager)。

3. 使用
   [Model Garden RAG API 筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_rag.ipynb)。

更多範例請參閱[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db.md.txt#examples)。

### 建立 RAG 語料庫

以下程式碼範例示範如何建立 RAG 語料庫，並將 Weaviate 執行個體設為其向量資料庫。

### REST

```bash
  # TODO(developer): Update the variables.
  PROJECT_ID = "YOUR_PROJECT_ID"
  # The HTTPS/HTTP Weaviate endpoint you created during provisioning.
  HTTP_ENDPOINT_NAME="https://your.weaviate.endpoint.com"

  # Your Weaviate collection name, which roughly corresponds to a Agent Platform Knowledge Engine Corpus.
  # For example, "MyCollectionName"
  # Note that the first letter needs to be capitalized.
  # Otherwise, Weaviate will capitalize it for you.
  WEAVIATE_COLLECTION_NAME="MyCollectionName"

  # The resource name of your Weaviate API Key your Secret.
  SECRET_NAME="MyWeaviateApiKeySecret"
  # The Secret Manager resource name containing the API Key for your Weaviate endpoint.
  # For example, projects/{project}/secrets/{secret}/versions/latest
  APIKEY_SECRET_VERSION="projects/${PROJECT_ID}/secrets/${SECRET_NAME}/versions/latest"

  # Select a Corpus display name.
  CORPUS_DISPLAY_NAME="SpecialCorpus"

  # Call CreateRagCorpus API and set all Vector DB Config parameters for Weaviate to create a new corpus associated to your selected Weaviate collection.
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
        "rag_vector_db_config" : {
                "weaviate": {
                      "http_endpoint": '\""${HTTP_ENDPOINT_NAME}"\"',
                      "collection_name": '\""${WEAVIATE_COLLECTION_NAME}"\"'
                },
          "api_auth" : {
                  "api_key_config": {
                        "api_key_secret_version": '\""${APIKEY_SECRET_VERSION}"\"'
                  }
          }
        }
    }'

  # TODO(developer): Update the variables.
  # Get operation_id returned in CreateRagCorpus.
  OPERATION_ID="your-operation-id"

  # Poll Operation status until done = true in the response.
  curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/operations/${OPERATION_ID}

  # Call ListRagCorpora API to verify the RAG corpus is created successfully.
  curl -sS -X GET \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora"
```

### Python


試用此範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python

import agentplatform
from agentplatform import types

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# weaviate_http_endpoint = "weaviate-http-endpoint"
# weaviate_collection_name = "weaviate-collection-name"
# weaviate_api_key_secret_manager_version = "projects/{PROJECT_ID}/secrets/{SECRET_NAME}/versions/latest"
# display_name = "test_corpus"
# description = "Corpus Description"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

# Configure embedding model (Optional)
embedding_model_config = types.RagEmbeddingModelConfig(
    vertex_prediction_endpoint=types.RagEmbeddingModelConfigVertexPredictionEndpoint(
        endpoint="publishers/google/models/text-embedding-005"
    )
)

# Configure Vector DB
vector_db = types.RagVectorDbConfigWeaviate(
    http_endpoint=weaviate_http_endpoint,
    collection_name=weaviate_collection_name,
)

corpus = client.rag.create_corpus(
    rag_corpus=types.RagCorpus(
        display_name=display_name,
        description=description,
        rag_vector_db_config=types.RagVectorDbConfig(
            weaviate=vector_db,
            api_auth=types.ApiAuth(
                api_key_config=types.ApiAuthApiKeyConfig(
                    api_key_secret_version=weaviate_api_key_secret_manager_version
                )
            ),
            rag_embedding_model_config=embedding_model_config,
        ),
    )
)
print(corpus)
# Example response:
# RagCorpus(name='projects/1234567890/locations/us-central1/ragCorpora/1234567890',
# display_name='test_corpus', description='Corpus Description', embedding_model_config=...
# ...
```

<br />

### 使用 RAG 檔案

[RAG API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload.md.txt) 負責處理檔案的上傳、匯入、列出與刪除。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的地區。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>：`RagCorpus` 資源的 ID。
- <var class="edit" scope="INPUT_FILE" translate="no">INPUT_FILE</var>：本機檔案的路徑。
- <var class="edit" scope="FILE_DISPLAY_NAME" translate="no">FILE_DISPLAY_NAME</var>：`RagFile` 的顯示名稱。
- <var class="edit" scope="RAG_FILE_DESCRIPTION" translate="no">RAG_FILE_DESCRIPTION</var>：`RagFile` 的說明。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/media:upload
```


請求 JSON 內文：

```
{
 "rag_file": {
  "display_name": "FILE_DISPLAY_NAME",
  "description": "RAG_FILE_DESCRIPTION"
 }
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl


將請求內文儲存在名為 `INPUT_FILE` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @INPUT_FILE \
     "https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/media:upload"
```

#### PowerShell


將請求內文儲存在名為 `INPUT_FILE` 的檔案中，並執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile INPUT_FILE `
    -Uri "https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/media:upload" | Select-Object -Expand Content
```
成功的回應會回傳 `RagFile` 資源。`RagFile.name` 欄位的最後一個組成部分是伺服器產生的 `rag_file_id`。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"
    # path = "path/to/local/file.txt"
    # display_name = "file_display_name"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    rag_file = client.rag.upload_file(
        corpus_name=corpus_name,
        path=path,
        display_name=display_name,
    )
    print(rag_file)
    # RagFile(name='projects/[PROJECT_ID]/locations/us-east5/ragCorpora/1234567890/ragFiles/09876543',
    #  display_name='file_display_name')

<br />

#### 匯入 RAG 檔案

檔案與資料夾可以從 Drive 或 Cloud Storage 匯入。

### REST

使用 SDK `response` 物件中的 `response.metadata`，可查看部分失敗、請求時間與回應時間。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的地區。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>：`RagCorpus` 資源的 ID。
- <var class="edit" scope="GCS_URIS" translate="no">GCS_URIS</var>：Cloud Storage 位置清單。範例：`gs://my-bucket1, gs://my-bucket2`。
- <var class="edit" scope="DRIVE_RESOURCE_ID" translate="no">DRIVE_RESOURCE_ID</var>：Drive 資源的 ID。範例：
  - `https://drive.google.com/file/d/ABCDE`
  - `https://drive.google.com/corp/drive/u/0/folders/ABCDEFG`
- <var class="edit" scope="DRIVE_RESOURCE_TYPE" translate="no">DRIVE_RESOURCE_TYPE</var>：Drive 資源的類型。選項：
  - `RESOURCE_TYPE_FILE` - 檔案
  - `RESOURCE_TYPE_FOLDER` - 資料夾
- <var class="edit" scope="CHUNK_SIZE" translate="no">CHUNK_SIZE</var>：選用：每個區塊應包含的 token 數量。
- <var class="edit" scope="CHUNK_OVERLAP" translate="no">CHUNK_OVERLAP</var>：選用：區塊之間重疊的 token 數量。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import
```


請求 JSON 內文：

```
{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": GCS_URIS
    },
    "google_drive_source": {
      "resource_ids": {
        "resource_id": DRIVE_RESOURCE_ID,
        "resource_type": DRIVE_RESOURCE_TYPE
      },
    }
  }
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl


將請求內文儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import"
```

#### PowerShell


將請求內文儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import" | Select-Object -Expand Content
```
成功的回應會回傳 `ImportRagFilesOperationMetadata` 資源。

下列範例示範如何從 Cloud Storage 匯入檔案。使用 `max_embedding_requests_per_min` 控制欄位，可限制 RAG Engine 在 `ImportRagFiles` 索引程序中呼叫嵌入模型的速率。此欄位的預設值為每分鐘 `1000` 次呼叫。

```bash
// Cloud Storage bucket/file location.
// Such as "gs://rag-e2e-test/"
GCS_URIS=YOUR_GCS_LOCATION

// Enter the QPM rate to limit RAG's access to your embedding model
// Example: 1000
EMBEDDING_MODEL_QPM_RATE=MAX_EMBEDDING_REQUESTS_PER_MIN_LIMIT

// ImportRagFiles
// Import a single Cloud Storage file or all files in a Cloud Storage bucket.
// Input: ENDPOINT, PROJECT_ID, RAG_CORPUS_ID, GCS_URIS
// Output: ImportRagFilesOperationMetadataNumber
// Use ListRagFiles to find the server-generated rag_file_id.
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${ENDPOINT}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": '\""${GCS_URIS}"\"'
    },
    "rag_file_chunking_config": {
      "chunk_size": 512
    },
    "max_embedding_requests_per_min": '"${EMBEDDING_MODEL_QPM_RATE}"'
  }
}'

// Poll the operation status.
// The response contains the number of files imported.
OPERATION_ID=OPERATION_ID
poll_op_wait ${OPERATION_ID}
```

下列範例示範如何從 Drive 匯入檔案。使用 `max_embedding_requests_per_min` 控制欄位，可限制 RAG Engine 在 `ImportRagFiles` 索引程序中呼叫嵌入模型的速率。此欄位的預設值為每分鐘 `1000` 次呼叫。

```bash
// Google Drive folder location.
FOLDER_RESOURCE_ID=YOUR_GOOGLE_DRIVE_FOLDER_RESOURCE_ID

// Enter the QPM rate to limit RAG's access to your embedding model
// Example: 1000
EMBEDDING_MODEL_QPM_RATE=MAX_EMBEDDING_REQUESTS_PER_MIN_LIMIT

// ImportRagFiles
// Import all files in a Google Drive folder.
// Input: ENDPOINT, PROJECT_ID, RAG_CORPUS_ID, FOLDER_RESOURCE_ID
// Output: ImportRagFilesOperationMetadataNumber
// Use ListRagFiles to find the server-generated rag_file_id.
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${ENDPOINT}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "google_drive_source": {
      "resource_ids": {
        "resource_id": '\""${FOLDER_RESOURCE_ID}"\"',
        "resource_type": "RESOURCE_TYPE_FOLDER"
      }
    },
    "max_embedding_requests_per_min": '"${EMBEDDING_MODEL_QPM_RATE}"'
  }
}'

// Poll the operation status.
// The response contains the number of files imported.
OPERATION_ID=OPERATION_ID
poll_op_wait ${OPERATION_ID}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    import agentplatform
    from agentplatform import types

    from google.genai import types as genai_types

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"
    # paths = ["gs://my_bucket/my_files_dir/*"]

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    response = client.rag.import_files(
        name=corpus_name,
        import_config=types.ImportRagFilesConfig(
            gcs_source=genai_types.GcsSource(uris=paths),
            rag_file_transformation_config=types.RagFileTransformationConfig(
                rag_file_chunking_config=types.RagFileChunkingConfig(
                    chunk_size=512,
                    chunk_overlap=100,
                )
            ),  # optional
            max_embedding_requests_per_min=900,  # optional
        ),
    )

    print(f"Imported {response.imported_rag_files_count} files.")
    # Example response:
    # Imported 2 files.

<br />

#### 取得 RAG 檔案

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的地區。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>：`RagCorpus` 資源的 ID。
- <var class="edit" scope="RAG_FILE_ID" translate="no">RAG_FILE_ID</var>：`RagFile` 資源的 ID。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID
```

如要傳送請求，請選擇下列其中一個選項：

#### curl


執行下列指令：

```
curl -X GET \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID"
```

#### PowerShell


執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID" | Select-Object -Expand Content
```
成功的回應會回傳 `RagFile` 資源。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # file_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}/ragFiles/{rag_file_id}"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    rag_file = client.rag.get_file(name=file_name)
    print(rag_file)
    # Example response:
    # RagFile(name='projects/1234567890/locations/us-east5/ragCorpora/11111111111/ragFiles/22222222222',
    # display_name='file_display_name', description='file description')

<br />

#### 列出 RAG 檔案

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的地區。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>：`RagCorpus` 資源的 ID。
- <var class="edit" scope="PAGE_SIZE" translate="no">PAGE_SIZE</var>：標準清單頁面大小。您可以更新 `page_size` 參數，調整每頁回傳的 `RagFiles` 數量。
- <var class="edit" scope="PAGE_TOKEN" translate="no">PAGE_TOKEN</var>：標準清單頁面 token。通常透過前一次 `VertexRagDataService.ListRagFiles` 呼叫的 `ListRagFilesResponse.next_page_token` 取得。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN
```

如要傳送請求，請選擇下列其中一個選項：

#### curl


執行下列指令：

```
curl -X GET \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN"
```

#### PowerShell


執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN" | Select-Object -Expand Content
```
您應該會收到成功狀態碼（2xx），以及指定 `RAG_CORPUS_ID` 底下的 `RagFiles` 清單。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    files_response = client.rag.list_files(name=corpus_name)
    for file in files_response.rag_files:
        print(file.display_name)
        print(file.name)
    # Example response:
    # g-drive_file.txt
    # projects/1234567890/locations/us-east5/ragCorpora/111111111111/ragFiles/222222222222
    # g_cloud_file.txt
    # projects/1234567890/locations/us-east5/ragCorpora/111111111111/ragFiles/333333333333

<br />

#### 刪除 RAG 檔案

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的地區。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>：`RagCorpus` 資源的 ID。
- <var class="edit" scope="RAG_FILE_ID" translate="no">RAG_FILE_ID</var>：`RagFile` 資源的 ID。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file_id}`。


HTTP 方法與 URL：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID
```

如要傳送請求，請選擇下列其中一個選項：

#### curl


執行下列指令：

```
curl -X DELETE \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID"
```

#### PowerShell


執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID" | Select-Object -Expand Content
```
成功的回應會回傳 `DeleteOperationMetadata` 資源。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # file_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}/ragFiles/{rag_file_id}"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    client.rag.delete_file(name=file_name)
    print(f"File {file_name} deleted.")
    # Example response:
    # Successfully deleted the RagFile.
    # File projects/1234567890/locations/us-east5/ragCorpora/1111111111/ragFiles/2222222222 deleted.

### 檢索上下文

當使用者提出問題或提供提示詞時，RAG 中的檢索元件會搜尋其知識庫，找出與查詢相關的資訊。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的地區。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="RAG_CORPUS_RESOURCE" translate="no">RAG_CORPUS_RESOURCE</var>：`RagCorpus` 資源的名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`。
- <var class="edit" scope="VECTOR_DISTANCE_THRESHOLD" translate="no">VECTOR_DISTANCE_THRESHOLD</var>：僅回傳向量距離小於閾值的上下文。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：用來取得相關上下文的查詢文字。
- <var class="edit" scope="SIMILARITY_TOP_K" translate="no">SIMILARITY_TOP_K</var>：要檢索的頂尖上下文數量。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts
```


請求 JSON 內文：

```
{
 "vertex_rag_store": {
    "rag_resources": {
      "rag_corpus": "RAG_CORPUS_RESOURCE",
    },
    "vector_distance_threshold": 0.8
  },
  "query": {
   "text": "TEXT",
   "similarity_top_k": SIMILARITY_TOP_K
  }
 }
```

如要傳送請求，請選擇下列其中一個選項：

#### curl


將請求內文儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts"
```

#### PowerShell


將請求內文儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts" | Select-Object -Expand Content
```
您應該會收到成功狀態碼（2xx）與相關 `RagFiles` 清單。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    import agentplatform

    from agentplatform import types
    from google.genai import types as genai_types

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/[PROJECT_ID]/locations/us-east5/ragCorpora/[rag_corpus_id]"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    response = client.rag.retrieve_contexts(
        vertex_rag_store=genai_types.VertexRagStore(
            rag_resources=[
                genai_types.VertexRagStoreRagResource(
                    rag_corpus=corpus_name,
                    # Optional: supply IDs from `rag.list_files()`.
                    # rag_file_ids=["rag-file-1", "rag-file-2", ...],
                )
            ],
        ),
        query=types.RagQuery(
            text="Hello World!",
            rag_retrieval_config=genai_types.RagRetrievalConfig(
                top_k=10,
                filter=genai_types.RagRetrievalConfigFilter(
                    vector_distance_threshold=0.5
                ),
            ),
        )
    )
    print(response)
    # Example response:
    # contexts {
    #   contexts {
    #     source_uri: "gs://your-bucket-name/file.txt"
    #     text: "....
    #   ....

### 產生內容

預測會控制產生內容的 LLM 方法。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的地區。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：用於產生內容的 LLM 模型。範例：`gemini-3.5-flash`
- <var class="edit" scope="GENERATION_METHOD" translate="no">GENERATION_METHOD</var>：用於產生內容的 LLM 方法。選項：`generateContent`、`streamGenerateContent`
- <var class="edit" scope="INPUT_PROMPT" translate="no">INPUT_PROMPT</var>：傳送給 LLM 用於產生內容的文字。請嘗試使用與已上傳 RAG 檔案相關的提示詞。
- <var class="edit" scope="RAG_CORPUS_RESOURCE" translate="no">RAG_CORPUS_RESOURCE</var>：`RagCorpus` 資源的名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`。
- <var class="edit" scope="SIMILARITY_TOP_K" translate="no">SIMILARITY_TOP_K</var>：選用：要檢索的頂尖上下文數量。
- <var class="edit" scope="VECTOR_DISTANCE_THRESHOLD" translate="no">VECTOR_DISTANCE_THRESHOLD</var>：選用：回傳向量距離小於閾值的上下文。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD
```


請求 JSON 內文：

```
{
 "contents": {
  "role": "user",
  "parts": {
    "text": "INPUT_PROMPT"
  }
 },
 "tools": {
  "retrieval": {
   "disable_attribution": false,
   "vertex_rag_store": {
    "rag_resources": {
      "rag_corpus": "RAG_CORPUS_RESOURCE",
    },
    "similarity_top_k": SIMILARITY_TOP_K,
    "vector_distance_threshold": VECTOR_DISTANCE_THRESHOLD
   }
  }
 }
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl


將請求內文儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD"
```

#### PowerShell


將請求內文儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD" | Select-Object -Expand Content
```
成功的回應會回傳產生出的內容並附上引文出處。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    from google import genai
    from google.genai import types as genai_types

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"

    rag_retrieval_tool = genai_types.Tool(
        retrieval=genai_types.Retrieval(
            vertex_rag_store=genai_types.VertexRagStore(
                rag_resources=[
                    genai_types.VertexRagStoreRagResource(
                        rag_corpus=corpus_name
                    )
                ],
                rag_retrieval_config=genai_types.RagRetrievalConfig(
                    top_k=10,
                    filter=genai_types.RagRetrievalConfigFilter(
                        vector_distance_threshold=0.5
                    ),
                ),
            ),
        )
    )

    # Create a GenAI SDK client to make a generate_content request
    genai_client = genai.Client(vertexai=True, project=PROJECT_ID, location="global")

    response = genai_client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Why is the sky blue?",
        config=genai_types.GenerateContentConfig(
            tools=[rag_retrieval_tool]
        ),
    )
    print(response.text)
    # Example response:
    #   The sky appears blue due to a phenomenon called Rayleigh scattering.
    #   Sunlight, which contains all colors of the rainbow, is scattered
    #   by the tiny particles in the Earth's atmosphere....
    #   ...

## 混合搜尋

Weaviate 資料庫支援混合搜尋，它結合語意搜尋與關鍵字搜尋，提高搜尋結果的相關性。在檢索搜尋結果時，語意（稠密向量）與關鍵字比對（稀疏向量）的相似度分數會結合起來，產生最終的排名結果。

### 使用 RAG Engine 檢索 API 進行混合搜尋

以下範例說明如何使用 RAG Engine 檢索 API 啟用混合搜尋。

### REST

```bash
  # TODO(developer): Update the variables.
  PROJECT_ID = "YOUR_PROJECT_ID"
  # The HTTPS/HTTP Weaviate endpoint you created during provisioning.
  HTTP_ENDPOINT_NAME="https://your.weaviate.endpoint.com"

  # Your Weaviate collection name, which roughly corresponds to a Agent Platform Knowledge Engine Corpus.
  # For example, "MyCollectionName"
  # Note that the first letter needs to be capitalized.
  # Otherwise, Weaviate will capitalize it for you.
  WEAVIATE_COLLECTION_NAME="MyCollectionName"

  # The resource name of your Weaviate API Key your Secret.
  SECRET_NAME="MyWeaviateApiKeySecret"
  # The Secret Manager resource name containing the API Key for your Weaviate endpoint.
  # For example, projects/{project}/secrets/{secret}/versions/latest
  APIKEY_SECRET_VERSION="projects/${PROJECT_ID}/secrets/${SECRET_NAME}/versions/latest"

  # Select a Corpus display name.
  CORPUS_DISPLAY_NAME="SpecialCorpus"

  # Call CreateRagCorpus API and set all Vector DB Config parameters for Weaviate to create a new corpus associated to your selected Weaviate collection.
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
        "rag_vector_db_config" : {
                "weaviate": {
                      "http_endpoint": '\""${HTTP_ENDPOINT_NAME}"\"',
                      "collection_name": '\""${WEAVIATE_COLLECTION_NAME}"\"'
                },
          "api_auth" : {
                  "api_key_config": {
                        "api_key_secret_version": '\""${APIKEY_SECRET_VERSION}"\"'
                  }
          }
        }
    }'

  # TODO(developer): Update the variables.
  # Get operation_id returned in CreateRagCorpus.
  OPERATION_ID="your-operation-id"

  # Poll Operation status until done = true in the response.
  curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/operations/${OPERATION_ID}

  # Call ListRagCorpora API to verify the RAG corpus is created successfully.
  curl -sS -X GET \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora"
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    import agentplatform

    from agentplatform import types
    from google.genai import types as genai_types

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/[PROJECT_ID]/locations/us-east5/ragCorpora/[rag_corpus_id]"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    response = client.rag.retrieve_contexts(
        vertex_rag_store=genai_types.VertexRagStore(
            rag_resources=[
                genai_types.VertexRagStoreRagResource(
                    rag_corpus=corpus_name,
                    # Optional: supply IDs from `rag.list_files()`.
                    # rag_file_ids=["rag-file-1", "rag-file-2", ...],
                )
            ],
        ),
        query=types.RagQuery(
            text="Hello World!",
            rag_retrieval_config=genai_types.RagRetrievalConfig(
                top_k=10,
                filter=genai_types.RagRetrievalConfigFilter(
                    vector_distance_threshold=0.5
                ),
            ),
        )
    )
    print(response)
    # Example response:
    # contexts {
    #   contexts {
    #     source_uri: "gs://your-bucket-name/file.txt"
    #     text: "....
    #   ....

<br />

### 使用混合搜尋與 RAG Engine 進行接地生成

以下範例說明如何使用混合搜尋與 RAG Engine 進行接地生成。

### REST

```bash
  # TODO(developer): Update the variables.
  PROJECT_ID = "YOUR_PROJECT_ID"
  # The HTTPS/HTTP Weaviate endpoint you created during provisioning.
  HTTP_ENDPOINT_NAME="https://your.weaviate.endpoint.com"

  # Your Weaviate collection name, which roughly corresponds to a Agent Platform Knowledge Engine Corpus.
  # For example, "MyCollectionName"
  # Note that the first letter needs to be capitalized.
  # Otherwise, Weaviate will capitalize it for you.
  WEAVIATE_COLLECTION_NAME="MyCollectionName"

  # The resource name of your Weaviate API Key your Secret.
  SECRET_NAME="MyWeaviateApiKeySecret"
  # The Secret Manager resource name containing the API Key for your Weaviate endpoint.
  # For example, projects/{project}/secrets/{secret}/versions/latest
  APIKEY_SECRET_VERSION="projects/${PROJECT_ID}/secrets/${SECRET_NAME}/versions/latest"

  # Select a Corpus display name.
  CORPUS_DISPLAY_NAME="SpecialCorpus"

  # Call CreateRagCorpus API and set all Vector DB Config parameters for Weaviate to create a new corpus associated to your selected Weaviate collection.
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
        "rag_vector_db_config" : {
                "weaviate": {
                      "http_endpoint": '\""${HTTP_ENDPOINT_NAME}"\"',
                      "collection_name": '\""${WEAVIATE_COLLECTION_NAME}"\"'
                },
          "api_auth" : {
                  "api_key_config": {
                        "api_key_secret_version": '\""${APIKEY_SECRET_VERSION}"\"'
                  }
          }
        }
    }'

  # TODO(developer): Update the variables.
  # Get operation_id returned in CreateRagCorpus.
  OPERATION_ID="your-operation-id"

  # Poll Operation status until done = true in the response.
  curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/operations/${OPERATION_ID}

  # Call ListRagCorpora API to verify the RAG corpus is created successfully.
  curl -sS -X GET \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora"
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    from google import genai
    from google.genai import types as genai_types

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"

    rag_retrieval_tool = genai_types.Tool(
        retrieval=genai_types.Retrieval(
            vertex_rag_store=genai_types.VertexRagStore(
                rag_resources=[
                    genai_types.VertexRagStoreRagResource(
                        rag_corpus=corpus_name
                    )
                ],
                rag_retrieval_config=genai_types.RagRetrievalConfig(
                    top_k=10,
                    filter=genai_types.RagRetrievalConfigFilter(
                        vector_distance_threshold=0.5
                    ),
                ),
            ),
        )
    )

    # Create a GenAI SDK client to make a generate_content request
    genai_client = genai.Client(vertexai=True, project=PROJECT_ID, location="global")

    response = genai_client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Why is the sky blue?",
        config=genai_types.GenerateContentConfig(
            tools=[rag_retrieval_tool]
        ),
    )
    print(response.text)
    # Example response:
    #   The sky appears blue due to a phenomenon called Rayleigh scattering.
    #   Sunlight, which contains all colors of the rainbow, is scattered
    #   by the tiny particles in the Earth's atmosphere....
    #   ...

<br />

## 後續步驟

- [在 Gemini Enterprise Agent Platform 上搭配 RAG Engine 使用 Pinecone](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-pinecone.md.txt)
