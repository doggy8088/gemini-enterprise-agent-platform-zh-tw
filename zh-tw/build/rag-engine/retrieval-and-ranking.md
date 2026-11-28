---
title: "擷取與排名"
original_title: "Retrieval and ranking"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK，但不支援資料落地（data residency）與 AXT 安全控制。

本頁說明重新排名（reranking）與排名器（ranker）的類型。本頁也示範如何使用 Gemini Enterprise Agent Platform 排名 API，對您擷取到的回應進行重新排名。

## 可用的重新排名器

| **Ranker options** | **Description** | **Latency** | **Accuracy** | **Pricing** |
|---|---|---|---|---|
| Agent Platform ranking API | Agent Platform 排名 API 是一個獨立的語意重新排名器，專為高精確度的相關性評分與低延遲而設計。如需 Agent Platform 排名 API 的更多資訊，請參閱[使用排名 API 提升搜尋與 RAG 品質](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking.md.txt)。 | 非常低（不到 100 毫秒） | 最先進的效能 | 依每次 RAG Engine 請求計費 |
| LLM reranker | LLM 重新排名器會另外呼叫 Gemini，評估區塊（chunk）與查詢的相關性。 | 高（1 至 2 秒） | 視模型而定 | LLM token 定價 |

## 使用 Agent Platform 排名 API

如要使用 Agent Platform 排名 API，您必須啟用 Discovery Engine API。所有支援的模型都可以在[使用排名 API 提升搜尋與 RAG 品質](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking#models)中找到。

下列程式碼範例示範如何在工具設定中啟用 Agent Platform 排名 API 的重新排名功能。

### Python

如需瞭解如何安裝或更新 Agent Platform SDK for Python，請參閱[安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk)。如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。

請替換範例程式碼中使用的下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的 Google Cloud 專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">MODEL_NAME</var>** ：用於產生內容的 LLM 模型。例如 `gemini-3.8-flash`。
- **<var translate="no">INPUT_PROMPT</var>**：傳送給 LLM 以產生內容的文字。
- **<var translate="no">RAG_CORPUS_RESOURCE</var>** ：RAG 語料庫資源的名稱。  
  格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`。
- **<var translate="no">SIMILARITY_TOP_K</var>**：選填：要擷取的頂尖內容數量。
- **<var translate="no">RANKER_MODEL_NAME</var>** ：用於重新排名的模型名稱。例如 `semantic-ranker-default@latest`。

```python
from vertexai import rag
from vertexai.generative_models import GenerativeModel, Tool
import vertexai

PROJECT_ID = "PROJECT_ID"
CORPUS_NAME = "projects/{PROJECT_ID}/locations/LOCATION/ragCorpora/RAG_CORPUS_RESOURCE"

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location="LOCATION")

config = rag.RagRetrievalConfig(
    top_k=10,
    ranking=rag.Ranking(
        rank_service=rag.RankService(
            model_name=RANKER_MODEL_NAME
        )
    )
)

rag_retrieval_tool = Tool.from_retrieval(
    retrieval=rag.Retrieval(
        source=rag.VertexRagStore(
            rag_resources=[
                rag.RagResource(
                    rag_corpus=CORPUS_NAME,
                )
            ],
            rag_retrieval_config=config
        ),
    )
)

rag_model = GenerativeModel(
    model_name="MODEL_NAME", tools=[rag_retrieval_tool]
)
response = rag_model.generate_content("INPUT_PROMPT")
print(response.text)
# Example response:
#   The sky appears blue due to a phenomenon called Rayleigh scattering.
#   Sunlight, which contains all colors of the rainbow, is scattered
#   by the tiny particles in the Earth's atmosphere....
#   ...
```

### REST

如要使用 Gemini 模型產生內容，請呼叫 Agent Platform `GenerateContent` API。在發出請求時指定 `RAG_CORPUS_RESOURCE`，模型就會自動從 RAG Engine 擷取資料。

請替換範例程式碼中使用的下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的 Google Cloud 專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">MODEL_NAME</var>** ：用於產生內容的 LLM 模型。例如 `gemini-3.8-flash`。
- **<var translate="no">GENERATION_METHOD</var>** ：用於產生內容的 LLM 方法。選項包括 `generateContent` 與 `streamGenerateContent`。
- **<var translate="no">INPUT_PROMPT</var>**：傳送給 LLM 以產生內容的文字。
- **<var translate="no">RAG_CORPUS_RESOURCE</var>** ：RAG 語料庫資源的名稱。  
  格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`。
- **<var translate="no">SIMILARITY_TOP_K</var>**：選填：要擷取的頂尖內容數量。
- **<var translate="no">RANKER_MODEL_NAME</var>** ：用於重新排名的模型名稱。例如 `semantic-ranker-default@latest`。

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_NAME:GENERATION_METHOD" \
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
        "rag_retrieval_config": {
          "top_k": SIMILARITY_TOP_K,
          "ranking": {
            "rank_service": {
              "model_name": "RANKER_MODEL_NAME"
            }
          }
        }
      }
    }
  }
}'
```

## 在 RAG Engine 中使用 LLM 重新排名器

本節介紹使用 LLM 重新排名器的先決條件與程式碼範例。

LLM 重新排名器僅支援 Gemini 模型；啟用 Gemini Enterprise Agent Platform 上的 RAG Engine API 後，即可存取這些模型。如要查看支援的模型清單，請參閱 [Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-rag-models#supported-gemini-models)。

如要使用 RAG Engine API 擷取相關內容，請按照下列步驟操作：

### Python

如需瞭解如何安裝或更新 Agent Platform SDK for Python，請參閱
[安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk)。
如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。

請替換程式碼範例中使用的下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的 Google Cloud 專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_RESOURCE</var>** ：RAG 語料庫資源的名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`。
- **<var translate="no">TEXT</var>**：用於取得相關內容的查詢文字。
- **<var translate="no">MODEL_NAME</var>**：用於重新排名的模型名稱。

```python
from vertexai import rag
import vertexai

PROJECT_ID = "PROJECT_ID"
CORPUS_NAME = "projects/[PROJECT_ID]/locations/LOCATION/ragCorpora/RAG_CORPUS_RESOURCE"
MODEL_NAME= "MODEL_NAME"

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location="LOCATION")

rag_retrieval_config = rag.RagRetrievalConfig(
    top_k=10,
    ranking=rag.Ranking(
        llm_ranker=rag.LlmRanker(
            model_name=MODEL_NAME
        )
    )
)

response = rag.retrieval_query(
    rag_resources=[
        rag.RagResource(
            rag_corpus=CORPUS_NAME,
        )
    ],
    text="TEXT",
    rag_retrieval_config=rag_retrieval_config,
)
print(response)
# Example response:
# contexts {
#   contexts {
#     source_uri: "gs://your-bucket-name/file.txt"
#     text: "....
#   ....
```

### REST

請替換程式碼範例中使用的下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的 Google Cloud 專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_RESOURCE</var>** ：RAG 語料庫資源的名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`。
- **<var translate="no">TEXT</var>**：用於取得相關內容的查詢文字。
- **<var translate="no">MODEL_NAME</var>**：用於重新排名的模型名稱。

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
      "text": "TEXT",
      "rag_retrieval_config": {
        "top_k": 10,
        "ranking": {
          "llm_ranker": {
            "model_name": "MODEL_NAME"
          }
        }
      }
    }
  }'
```

## 後續步驟

- 如需進一步瞭解 Gemini Enterprise Agent Platform 上的 RAG Engine API，請參閱下列內容：

  - [`GenerateContentResponse`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt)

  - [`RagEngineConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagEngineConfig.md.txt)

  - [`RagChunk`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagChunk.md.txt)

  - [`RagContexts`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagContexts.md.txt)

  - [`RagFileTransformationConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagFileTransformationConfig.md.txt)

  - [`RagQuery`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagQuery.md.txt)

- [管理您的 RAG 知識庫（語料庫）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus.md.txt)
