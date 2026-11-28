---
title: "使用 Vertex AI Search"
original_title: "Use Vertex AI Search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-vertexai-search"
lastmod: "2026-11-20T00:25:24+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與 CMEK。不支援資料落地（data residency）與 AXT 安全控制。

> [!NOTE]
> 如需查看 Gemini Enterprise Agent Platform 上的 RAG Engine 搭配 Agent Search 的範例，請在下列任一環境中執行「RAG Engine with Agent Search」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_vertex_ai_search.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Frag-engine%2Frag_engine_vertex_ai_search.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/rag-engine/rag_engine_vertex_ai_search.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_vertex_ai_search.ipynb)

本頁介紹 Agent Search 與 RAG Engine 的整合。

Agent Search 提供一套解決方案，用於在 Gemini Enterprise Agent Platform RAG 應用程式中檢索與管理資料。將 Agent Search 用作檢索後端，可以提升效能、擴充性與整合的便利性。

- **更佳的效能與擴充性**：Agent Search 專為以極低延遲處理大量資料而設計。這代表 RAG 應用程式的回應時間更快、效能更好，尤其在處理複雜或龐大的知識庫時。

- **簡化的資料管理**：從各種來源匯入資料，例如網站、BigQuery 資料集與 Cloud Storage 值區，可簡化您的[資料擷取程序](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)。

- **無縫整合**：Agent Platform 內建與 Agent Search 的整合，讓您可以選取 Agent Search 作為 RAG 應用程式的語料庫後端。這簡化了整合程序，並有助於確保各元件之間的最佳相容性。

- **更高的 LLM 輸出品質**：運用 Agent Search 的檢索能力，可以確保 RAG 應用程式從語料庫中檢索出最相關的資訊，進而讓 LLM 生成的輸出更準確、資訊更豐富。

## Agent Search

[Agent Search](https://docs.cloud.google.com/generative-ai-app-builder/docs/enterprise-search-introduction) 結合了深度的資訊檢索、自然語言處理，以及大型語言模型（LLM）處理的最新功能，有助於理解使用者意圖，並為使用者回傳最相關的結果。

使用 Agent Search，您可以用自己掌控的資料，打造 Google 品質的搜尋應用程式。

### 設定 Agent Search

如要設定 Agent Search，請執行下列步驟：

1. [建立搜尋資料存放區](https://docs.cloud.google.com/generative-ai-app-builder/docs/create-data-store-es)。

2. [建立搜尋應用程式](https://docs.cloud.google.com/generative-ai-app-builder/docs/create-engine-es)。

## 將 Agent Search 用作 RAG Engine 的檢索後端

Agent Search 設定完成後，請依照以下步驟，將它設為 RAG 應用程式的檢索後端。

### 將 Agent Search 設為檢索後端以建立 RAG 語料庫

以下程式碼範例示範如何將 Agent Search 設定為 RAG 語料庫的檢索後端。

### REST

如要使用命令列建立 RAG 語料庫，請執行下列步驟：

1. 建立 RAG 語料庫

   請替換程式碼範例中使用的下列變數：
   - **<var translate="no">PROJECT_ID</var>**：您的 Google Cloud 專案 ID。
   - **<var translate="no">LOCATION</var>**：處理請求的地區。
   - **<var translate="no">DISPLAY_NAME</var>**：您要建立的 RAG 語料庫顯示名稱。
   - **<var translate="no">ENGINE_NAME</var>**：Agent Search 引擎或 Agent Search Datastore 的完整資源名稱。例如，

     `projects/PROJECT_NUMBER/locations/LOCATION/collections/default_collection/engines/ENGINE_NAME/servingConfigs/default_search`

   ```bash
   curl -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora" \
   -d '{
     "display_name" : "DISPLAY_NAME",
     "vertex_ai_search_config" : {
       "serving_config": "ENGINE_NAME/servingConfigs/default_search"
     }
   }'
   ```
2. 監控進度

   請替換程式碼範例中使用的下列變數：
   - **<var translate="no">PROJECT_ID</var>**：您的 Google Cloud 專案 ID。
   - **<var translate="no">LOCATION</var>**：處理請求的地區。
   - **<var translate="no">OPERATION_ID</var>**：RAG 語料庫建立作業的 ID。

   ```bash
   curl -X GET \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID"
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
# vertex_ai_search_engine_name = "projects/{PROJECT_ID}/locations/{LOCATION}/collections/default_collection/engines/{ENGINE_ID}"
# display_name = "test_corpus"
# description = "Corpus Description"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

# Configure Search
vertex_ai_search_config = types.VertexAiSearchConfig(
    serving_config=f"{vertex_ai_search_engine_name}/servingConfigs/default_search",
)

corpus = client.rag.create_corpus(
    rag_corpus=types.RagCorpus(
        display_name=display_name,
        description=description,
        vertex_ai_search_config=vertex_ai_search_config,
    ),
)
print(corpus)
# Example response:
# RagCorpus(name='projects/1234567890/locations/us-central1/ragCorpora/1234567890',
# display_name='test_corpus', description='Corpus Description'.
# ...
```

<br />

### 使用 RAG API 檢索上下文

RAG 語料庫建立後，可以透過 `RetrieveContexts` API 從 Agent Search 檢索相關上下文。

### REST

以下程式碼範例示範如何使用 REST 檢索上下文。

請替換程式碼範例中使用的下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的 Google Cloud 專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的地區。
- **<var translate="no">RAG_CORPUS_RESOURCE</var>**：RAG 語料庫資源的名稱。

  格式：
  `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}.`
- **<var translate="no">TEXT</var>**：用來取得相關上下文的查詢文字。

```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts" \
  -d '{
    "vertex_rag_store": {
      "rag_resources": {
        "rag_corpus": "RAG_CORPUS_RESOURCE"
      }
    },
    "query": {
      "text": "TEXT"
    }
  }'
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

### 使用 Agent Platform Gemini API 產生內容

### REST

如要使用 Gemini 模型產生內容，請呼叫 Agent Platform `GenerateContent` API。在請求中指定 `RAG_CORPUS_RESOURCE`，系統就會自動從 Agent Search 檢索資料。

請替換範例程式碼中的下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的 Google Cloud 專案 ID。

- **<var translate="no">LOCATION</var>**：處理請求的地區。

- **<var translate="no">MODEL_ID</var>**：用於產生內容的 LLM 模型。例如 `gemini-3.8-flash`。

- **<var translate="no">GENERATION_METHOD</var>**：用於產生內容的 LLM 方法。例如 `generateContent`、`streamGenerateContent`。

- **<var translate="no">INPUT_PROMPT</var>**：傳送給 LLM 用於產生內容的文字。請嘗試使用與 Agent Search 中文件相關的提示詞。

- **<var translate="no">RAG_CORPUS_RESOURCE</var>**：RAG 語料庫資源的名稱。格式：
  `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`。

- **<var translate="no">SIMILARITY_TOP_K</var>**：選用：要檢索的頂尖上下文數量。

  ```bash
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD" \
  -d '{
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
              "rag_corpus": "RAG_CORPUS_RESOURCE"
            },
          "similarity_top_k": SIMILARITY_TOP_K
        }
      }
    }
  }'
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

- [檢索與排名](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking.md.txt)
