---
title: "CMEK"
original_title: "Cmek"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/cmek"
lastmod: "2026-11-20T00:25:30+00:00"
---

Agent Retrieval（前身為 Vector Search 2.0）可讓您使用透過 [Cloud Key Management Service](https://docs.cloud.google.com/kms/docs/key-management-service.md.txt) 管理的加密金鑰，保護靜態資料。
這項整合讓您能掌控用於加密核心客戶內容的金鑰，包括輪替與撤銷這些金鑰的能力。

依預設，資料會使用 Google 管理的平台預設金鑰加密。
CMEK 讓您能直接掌控加密金鑰。

> [!NOTE]
> **注意：** 不支援手動與自動重新加密（在不停機的情況下，將核心內容重新包裝至新的金鑰版本）。

如需更多資訊，請參閱
[Customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)
文件。

## 必要條件與限制

如要在 [Collections](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt) 中使用 CMEK，必須符合下列必要條件與限制：

- Cloud KMS 金鑰必須與其所保護的 [Collection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt) 位於相同的 Google Cloud 區域。例如，
  位於 `us-central1` 區域的 Collection 必須使用位於
  `us-central1` 的 Cloud KMS 金鑰。

- 您必須將 Per-Product-Per-Project (P4) 服務帳戶的
  `cryptoKeyEncrypterDecrypter` 角色授予您的 Cloud KMS 金鑰。P4 服務帳戶
  採用以下格式：
  `service-${CONSUMER_PROJECT_NUMBER}@gcp-sa-vectorsearch.iam.gserviceaccount.com`

> [!WARNING]
> **警告：** 不得立即刪除先前的金鑰版本，以免加密資料遺失。請至少保留 30 天。

## 建立受 CMEK 保護的 Collection

符合所有必要條件後，您可以使用 gcloud CLI、REST API 或
Python SDK 建立已啟用 CMEK 的新 Collection。

### 使用 gcloud CLI

使用 `--kms-key`
引數指定 Cloud KMS 金鑰的完整資源 ID：

    gcloud vector-search collections create [COLLECTION_ID] \
        --kms-key projects/[KMS_PROJECT_ID]/locations/[REGION]/keyRings/[KEY_RING]/cryptoKeys/[KEY]

### 使用 REST API

在 `POST` 請求的主體中加入 `encryption_spec`：

```restructuredtext
{
  "encryption_spec": {
    "crypto_key_name": "projects/[PROJECT_ID]/locations/[REGION]/keyRings/[KEY_RING]/cryptoKeys/[KEY]"
  }
}
```

### 使用 Python SDK

使用 Python SDK：

```python
   
request = vectorsearch_v1beta.CreateCollectionRequest(
    parent=f"projects/{PROJECT_ID}/locations/{LOCATION}",
    collection_id=collection_id,
    collection={
        "data_schema": {...},
        "vector_schema": {...},
        # Specifies the customer-managed encryption key spec for a Collection
        "encryption_spec": {
            "crypto_key_name": f"projects/{PROJECT_ID}/locations/{LOCATION}/keyRings/{KEY_RING}/cryptoKeys/{KEY}"
        }
    },
)

operation = vector_search_service_client.create_collection(request=request)
operation.result()
```

## 將 Data Objects 從非 CMEK 的 Collection 遷移至已啟用 CMEK 的 Collection

現有的 Collection 無法啟用 CMEK。您必須改為將
Data Objects 遷移至已啟用 CMEK 的新 Collection。

操作方式如下：

1. 將 Data Objects 從現有的 Collection 匯出至 Cloud Storage
   bucket。

2. [建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/cmek.md.txt#create)已啟用 CMEK 的新 Collection。

3. [將 Data Objects 匯入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#import)該
   Collection。

## 金鑰輪替

當金鑰在 Cloud KMS 中輪替時，新資料會使用主要金鑰
版本加密，而現有資料仍以先前版本加密。如需
詳細資訊，請參閱 [Key rotation](https://cloud.google.com/kms/docs/key-rotation)。

## 金鑰撤銷

撤銷或停用金鑰會立即停用該 Collection。相關聯的
ANN 索引會自動取消部署，記憶體中的資料也會被清除。
對該 Collection 的讀取、寫入與搜尋操作將會失敗。

即使金鑰還原，Collection 也不會自動重新啟用。

> [!NOTE]
> **注意：** 如需緊急復原，請聯絡支援團隊。若金鑰在撤銷後 7 天內還原，資料仍可復原。

## CMEK 支援的資源

CMEK 涵蓋的 Gemini Enterprise Agent Platform 資源如下。
Preview 功能的 CMEK 支援同樣處於 Preview 狀態。

| 資源 | 加密的內容 | 文件連結 |
|---|---|---|
| [Dataset](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets.md.txt) | `DataItems` 與 `Annotations` 的所有使用者匯入資料（例如文字內容）。<br /> 使用者建立的內容，例如 `AnnotationSpecs, ColumnSpecs`。 | [Create a dataset for training classification and regression models](https://docs.cloud.google.com/vertex-ai/docs/tabular-data/classification-regression/create-dataset) <br /> [Create a dataset for training forecast models](https://docs.cloud.google.com/vertex-ai/docs/tabular-data/forecasting/create-dataset) |
| [Index](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.indexes.md.txt) | Vector Search 在 Gemini Enterprise Agent Platform 索引中使用的所有資料檔案，這些索引儲存在 Cloud Storage、Pub/Sub 與內部儲存空間。Index 與 IndexEndpoint 必須使用相同金鑰建立。<br /> Collection 內的所有索引都必須使用相同金鑰建立。 | Vector Search 中的 [Manage indexes](https://docs.cloud.google.com/vertex-ai/docs/vector-search/create-manage-index)：<br /> [Manage indexes in Vector Search 2](https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/indexes/indexes) |
| [Collections](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt) | *Collections* 用於儲存相關的 Data Objects。 | [Manage collections in Vector Search 2](https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/collections/collections) |
| [DataObjects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt) | Collections 將資料儲存為稱為 Data Objects 的個別 JSON 物件。 | [Manage Data Objects in Vector Search 2](https://docs.cloud.google.com/vertex-ai/docs/vector-search-2/data-objects/data-objects) |
