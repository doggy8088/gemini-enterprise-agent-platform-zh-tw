---
title: "使用 Pinecone"
original_title: "Use Pinecone"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-pinecone"
lastmod: "2026-11-20T00:25:38+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與 CMEK。不支援資料落地（data residency）與 AXT 安全控制。

> [!NOTE]
> 如需查看在 Gemini Enterprise Agent Platform 上搭配 Pinecone 使用 RAG Engine 的範例，請在下列任一環境中執行「RAG Engine with Pinecone」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_pinecone.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Frag-engine%2Frag_engine_pinecone.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/rag-engine/rag_engine_pinecone.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_pinecone.ipynb)

本頁說明如何將您的 RAG 語料庫連接到您的 [Pinecone](https://www.pinecone.io/) 資料庫。

您也可以搭配這份筆記本 [RAG Engine with Pinecone](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_pinecone.ipynb) 一起操作。

您可以搭配 RAG Engine 使用您的 Pinecone 資料庫執行個體，進行索引與向量相似度搜尋。相似度搜尋是一種找出與您正在尋找的文字相似的文字片段的方法，這需要使用[嵌入模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models.md.txt)。嵌入模型會為每個受比較的文字片段產生向量資料。相似度搜尋用於擷取語意上下文進行[接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)，讓 LLM 能傳回最準確的內容。

有了 RAG Engine，您可以繼續使用完全代管的向量資料庫執行個體，其佈建由您負責。RAG Engine 使用您的向量資料庫進行儲存、索引管理與搜尋。

## 評估是否搭配 RAG Engine 使用 Pinecone

請檢視下列事項，評估使用 Pinecone 資料庫是否為您的 RAG 應用程式的最佳選擇：

- 您必須自行建立、設定並管理 Pinecone 資料庫執行個體的擴充。

- RAG Engine 使用您索引上的預設命名空間。請確保此命名空間不會被其他任何事物修改。

- 您必須提供 Pinecone API 金鑰，讓 RAG Engine 能與 Pinecone 資料庫互動。RAG Engine 不會儲存及管理您的 Pinecone API 金鑰。您必須改為執行下列事項：

  - 將金鑰儲存在 Google Cloud Secret Manager 中。
  - 授予您專案的服務帳戶存取密鑰的權限。
  - 將密鑰的資源名稱提供給 RAG Engine 存取。
  - 當您與 RAG 語料庫互動時，RAG Engine 會使用您的服務帳戶存取您的密鑰資源。

  - RAG 語料庫與 Pinecone 索引為一對一對應。此關聯是在 [`ragCorpora.create` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/create)或 [`ragCorpora.patch` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/patch)中建立的。

## 建立 Pinecone 索引

如要建立 Pinecone 索引，您必須依照下列步驟操作：

1. 請參閱 [Pinecone 快速入門指南](https://docs.pinecone.io/guides/get-started/quickstart)，取得必須在索引上指定的索引設定，讓索引與 RAG 語料庫相容。

2. 您應確保 [Pinecone 索引](https://docs.pinecone.io/guides/indexes/understanding-indexes)的位置與您使用 RAG Engine 的位置相同或相近，原因如下：

   - 您希望維持較低的延遲。
   - 您希望符合適用法律所定的資料落地要求。
3. 建立 Pinecone 索引時，請指定要搭配 RAG Engine 使用的嵌入維度。下表提供各模型的維度大小或維度大小所在位置：

   | 模型 | 維度大小 |
   |---|---|
   | 第一方 Gecko | 768 |
   | 微調後的第一方 Gecko | 768 |
   | E5 | 請參閱[使用 OSS 嵌入模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models.md.txt#use-oss-embedding-models)。 |

4. 從下列支援的距離指標中選擇一種：

   - `cosine`
   - `dotproduct`
   - `euclidean`
5. 選用：建立以 Pod 為基礎的索引時，您必須在 `pod.metadata_config.indexed` 欄位上指定 `file_id`。如需更多資訊，請參閱[選擇性中繼資料索引](https://docs.pinecone.io/guides/indexes/configure-pod-based-indexes#selective-metadata-indexing)。

## 建立 Pinecone API 金鑰

RAG Engine 只能使用您的 API 金鑰進行驗證與授權，才能連接到您的 Pinecone 索引。您必須依照 [Pinecone 官方驗證指南](https://docs.pinecone.io/guides/get-started/authentication)，在您的 Pinecone 專案中設定以 API 金鑰為基礎的驗證。

## 將 API 金鑰儲存在 Secret Manager 中

API 金鑰含有敏感個人識別資訊（SPII），須遵守法律要求。如果 SPII 資料外洩或遭濫用，個人可能面臨重大風險或傷害。為了在使用 RAG Engine 時將個人風險降至最低，請勿自行儲存及管理 API 金鑰，並避免分享未加密的 API 金鑰。

為了保護 SPII，您必須執行下列事項：

1. 將 API 金鑰儲存在 [Secret Manager](https://cloud.google.com/security/products/secret-manager) 中。

2. 授予 RAG Engine 服務帳戶存取您密鑰的權限，並在密鑰資源層級管理存取控制。

   1. 前往您[專案的權限頁面](https://console.cloud.google.com/iam-admin/iam?_ga=2.174137698.1529967577.1726609616-1380734187.1726608127)。

   2. 啟用「Include Google-provided role grants」選項。

   3. 找到服務帳戶，其格式如下：

      `service-{project number}@gcp-sa-vertex-rag.iam.gserviceaccount.com`
   4. 編輯服務帳戶的主體。

   5. 將 `Secret Manager Secret Accessor` 角色加入服務帳戶。

3. 在建立或更新 RAG 語料庫時，將密鑰資源名稱傳給 RAG Engine，並儲存該密鑰資源名稱。

向您的 Pinecone 索引發出 API 請求時，RAG Engine 會使用各服務帳戶，從您專案的 Secret Manager 中讀取與您密鑰資源對應的 API 金鑰。

## 佈建 RAG Engine 服務帳戶

當您在專案中建立第一個 RAG 語料庫時，RAG Engine 會建立一個專用服務帳戶。您可以從專案的 [Identity and Access Management 頁面](https://console.cloud.google.com/iam-admin/iam)找到您的服務帳戶。

服務帳戶採用下列固定格式：

`service-{project number}@gcp-sa-vertex-rag.iam.gserviceaccount.com`

例如：

`service-123456789@gcp-sa-vertex-rag.iam.gserviceaccount.com`

## 準備 RAG 語料庫

如要搭配 RAG Engine 使用 Pinecone 索引，您必須在建立 RAG 語料庫的階段將索引與語料庫建立關聯。關聯建立後，此繫結在 RAG 語料庫的整個生命週期內都是永久的。關聯可透過 `CreateRagCorpus` 或 `UpdateRagCorpus` API 完成。

關聯要視為完成，您必須在 RAG 語料庫上設定三個關鍵欄位：

- **`rag_vector_db_config.pinecone`**：此欄位可協助您設定要與 RAG 語料庫建立關聯的向量資料庫選擇，且必須在 `CreateRagCorpus` API 呼叫時設定。如果未設定，系統會將預設的向量資料庫選擇 `RagManagedDb` 指派給您的 RAG 語料庫。

- **`rag_vector_db_config.pinecone.index_name`**：這是用來建立搭配 RAG 語料庫使用的 Pinecone 索引的名稱。您可以在 `CreateRagCorpus` 呼叫時設定此名稱，也可以在呼叫 `UpdateRagCorpus` API 時指定。

- **`rag_vector_db_config.api_auth.api_key_config.api_key_secret_version`**：這是儲存在 Secret Manager 中、含有您 Pinecone API 金鑰的密鑰完整資源名稱。您可以在 `CreateRagCorpus` 呼叫時設定此名稱，也可以在呼叫 `UpdateRagCorpus` API 時指定。在您指定此欄位之前，無法將資料匯入 RAG 語料庫。

  此欄位應採用下列格式：

  `projects/{PROJECT_NUMBER}/secrets/{SECRET_ID}/versions/{VERSION_ID}`

## 建立 RAG 語料庫

如果您能取得 Pinecone 索引名稱與[已設定權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-pinecone.md.txt#store-api-key-in-secret-manager)的密鑰資源名稱，就可以建立 RAG 語料庫，並將其與 Pinecone 索引建立關聯，如以下範例程式碼所示。

如果是第一次建立 RAG 語料庫，您還不會備妥服務帳戶資訊。不過，這些欄位為選填，可以使用 `UpdateRagCorpus` API 與 RAG 語料庫建立關聯。

如需瞭解如何在不提供服務帳戶資訊的情況下建立 RAG 語料庫，請參閱[在沒有索引名稱或 API 金鑰的情況下建立 RAG 語料庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-pinecone#create-corpus-without-name-or-key)。

### Python


在嘗試此範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python

import agentplatform
from agentplatform import types

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# pinecone_index_name = "pinecone-index-name"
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
vector_db = types.RagVectorDbConfig(
    pinecone=types.RagVectorDbConfigPinecone(
        index_name=pinecone_index_name,
    ),
    api_auth=types.ApiAuth(
        api_key_config=types.ApiAuthApiKeyConfig(
            api_key_secret_version=pinecone_api_key_secret_manager_version
        )
    ),
    rag_embedding_model_config=embedding_model_config,
)

corpus = client.rag.create_corpus(
    rag_corpus=types.RagCorpus(
        display_name=display_name,
        description=description,
        rag_vector_db_config=vector_db,
    )
)
print(corpus)
# Example response:
# RagCorpus(name='projects/1234567890/locations/us-central1/ragCorpora/1234567890',
# display_name='test_corpus', description='Corpus Description', embedding_model_config=...
# ...
```

### REST

```bash
   # Set your project ID under which you want to create the corpus
   PROJECT_ID = "YOUR_PROJECT_ID"

   # Choose a display name for your corpus
   CORPUS_DISPLAY_NAME=YOUR_CORPUS_DISPLAY_NAME

   # Set your Pinecone index name
   PINECONE_INDEX_NAME=YOUR_INDEX_NAME

   # Set the full resource name of your secret. Follows the format
   # projects/{PROJECT_NUMER}/secrets/{SECRET_ID}/versions/{VERSION_ID}
   SECRET_RESOURCE_NAME=YOUR_SECRET_RESOURCE_NAME

   # Call CreateRagCorpus API with all the Vector DB information.
   # You can also add the embedding model choice or set other RAG corpus parameters on
   # this call per your choice.
   curl -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://us-central1-aiplatform.googleapis.com}/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora -d '{
         "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
         "rag_vector_db_config" : {
            "pinecone": {"index_name": '\""${PINECONE_INDEX_NAME}"\"'},
            "api_auth": {"api_key_config":
                  {"api_key_secret_version": '\""${SECRET_RESOURCE_NAME}"\"'}
            }
         }
      }'

   # To poll the status of your RAG corpus creation, get the operation_id returned in
   # response of your CreateRagCorpus call.
   OPERATION_ID="YOUR_OPERATION_ID"

   # Poll Operation status until done = true in the response.
   # The response to this call will contain the ID for your created RAG corpus
   curl -X GET \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/operations/${OPERATION_ID}
```

<br />

## 在沒有索引名稱或 API 金鑰的情況下建立 RAG 語料庫

如果這是您的第一個 RAG 語料庫，且您無法取得服務帳戶詳細資料，或尚未完成 Pinecone 索引的[佈建步驟](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-pinecone#provision-service-account)，您仍然可以建立 RAG 語料庫。您可以先將 RAG 語料庫與空的 Pinecone 設定建立關聯，稍後再補上詳細資料。

必須考量下列事項：

- 未提供索引名稱與 API 金鑰密鑰名稱時，無法將檔案匯入 RAG 語料庫。

- 如果您為 RAG 語料庫選擇 Pinecone 作為向量資料庫，之後無法改為其他資料庫。

以下程式碼範例示範如何在不提供 Pinecone 索引名稱或 API 密鑰名稱的情況下建立使用 Pinecone 的 RAG 語料庫。之後可使用 `UpdateRagCorpus` API 指定缺少的資訊。

### Python

```python
import vertexai
from vertexai.preview import rag

# Set Project
PROJECT_ID = "YOUR_PROJECT_ID"
vertexai.init(project=PROJECT_ID, location="us-central1")

# Configure the Pinecone vector DB information
vector_db = rag.Pinecone()

# Name your corpus
DISPLAY_NAME = "YOUR_CORPUS_NAME"

rag_corpus = rag.create_corpus(display_name=DISPLAY_NAME, vector_db=vector_db)
```

### REST

```bash
# Set your project ID under which you want to create the corpus
PROJECT_ID = "YOUR_PROJECT_ID"

# Choose a display name for your corpus
CORPUS_DISPLAY_NAME=YOUR_CORPUS_DISPLAY_NAME

# Call CreateRagCorpus API with all the Vector DB information.
# You can also add the embedding model choice or set other RAG corpus parameters on
# this call per your choice.
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://us-central1-aiplatform.googleapis.com}/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora -d '{
      "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
      "rag_vector_db_config" : {
         "pinecone": {}
      }
   }'

# To poll the status of your RAG corpus creation, get the operation_id returned in
# response of your CreateRagCorpus call.
OPERATION_ID="YOUR_OPERATION_ID"

# Poll Operation status until done = true in the response.
# The response to this call will contain the ID for your created RAG corpus
curl -X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/operations/${OPERATION_ID}
```

## 更新 RAG 語料庫

`UpdateRagCorpus` API 可讓您更新向量資料庫設定。如果先前尚未設定 Pinecone 索引名稱與 API 金鑰密鑰版本，您可以使用 Pinecone API 更新這些欄位。向量資料庫的選擇無法更新。提供 API 金鑰密鑰為選用事項。不過，如果您未指定 API 金鑰密鑰，您可以將資料匯入 RAG 語料庫。

| 欄位 | 可變性 | 必填或選填 |
|---|---|---|
| `rag_vector_db_config.vector_db` | 做出選擇後不可變更。 | 必填 |
| `rag_vector_db_config.pinecone.index_name` | 在 RAG 語料庫上設定該欄位後不可變更。 | 必填 |
| `rag_vector_db_config.api_auth.api_key_config.api_key_secret_version` | 可變更。設定 API 金鑰後，無法移除該金鑰。 | 選填 |

### Python

```python
import vertexai
from vertexai.preview import rag

# Set Project
PROJECT_ID = "YOUR_PROJECT_ID"
vertexai.init(project=PROJECT_ID, location="us-central1")

# Configure the Pinecone vector DB information
vector_db = rag.Pinecone(index_name=)

# Name your corpus
DISPLAY_NAME = "YOUR_CORPUS_NAME"

rag_corpus = rag.create_corpus(display_name=DISPLAY_NAME, vector_db=vector_db)
```

### REST

```bash
# Set your project ID for the corpus that you want to create.
PROJECT_ID = "YOUR_PROJECT_ID"

# Set your Pinecone index name
PINECONE_INDEX_NAME=YOUR_INDEX_NAME

# Set the full resource name of your secret. Follows the format
# projects/{PROJECT_NUMER}/secrets/{SECRET_ID}/versions/{VERSION_ID}
SECRET_RESOURCE_NAME=YOUR_SECRET_RESOURCE_NAME

# Call UpdateRagCorpus API with the Vector DB information.
curl -X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://us-central1-aiplatform.googleapis.com}/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora -d '{
      "rag_vector_db_config" : {
         "pinecone": {"index_name": '\""${PINECONE_INDEX_NAME}"\"'},
         "api_auth": {"api_key_config":
               {"api_key_secret_version": '\""${SECRET_RESOURCE_NAME}"\"'}
         }
      }
   }'

# To poll the status of your RAG corpus creation, get the operation_id returned in
# response of your CreateRagCorpus call.
OPERATION_ID="YOUR_OPERATION_ID"

# Poll Operation status until done = true in the response.
# The response to this call will contain the ID for your created RAG corpus
curl -X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://us-central1-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/us-central1/operations/${OPERATION_ID}
```

## 後續步驟

- [搭配 RAG Engine 使用 Gemini Enterprise Agent Platform Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-vertexai-vector-search)
