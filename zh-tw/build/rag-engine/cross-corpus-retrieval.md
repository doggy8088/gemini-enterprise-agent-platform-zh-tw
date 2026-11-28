---
title: "跨語料庫檢索"
original_title: "Cross Corpus Retrieval"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/cross-corpus-retrieval"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與 CMEK。不支援資料落地與 AXT 安全控制。

**重要事項**：建立 RAG 語料庫時，請設定語料庫的 `description`。`description` 在建立後無法編輯。**高品質的說明對有效的跨語料庫檢索至關重要**，因為系統會依據這些說明，為您的查詢選取適當的語料庫。

本頁說明兩個支援 RAG 跨語料庫檢索的 API：AsyncRetrieveContexts 與 AskContexts，其後端由代理式檢索 (Agentic Retrieval) 驅動。

AsyncRetrieveContexts API：這是一個非同步 API，可讓使用者從多個受 RAG 管理的語料庫中檢索相關上下文。這是一個長時間執行的 API。使用者可使用作業 ID 取得查詢的狀態與結果。

AskContexts API：這是一個同步 API，會搜尋多個受 RAG 管理的語料庫，直接產生查詢的答案。

**重要事項**：如要使用此功能，您必須在專案中將 **Agent Platform User** 角色授予 RAG Engine on Gemini Enterprise Agent Platform 服務帳戶：`service-[Your project's automatically generated project number]@gcp-sa-vertex-rag.iam.gserviceaccount.com`。

**重要事項**：此功能僅在 `us-central1` 提供。

## 系統架構與語料庫選取

本節說明 RAG 跨語料庫檢索系統的架構，以及它如何為檢索選取適當的語料庫。

### 系統架構

跨語料庫檢索系統採用代理式方法，協調跨多個語料庫的檢索作業。架構的高階總覽包含下列元件：

- 協調器／路由器 (Orchestrator/Router)：接收使用者查詢，並協調檢索流程。
- 規劃代理程式 (Planning Agent)：分析查詢，並依據各語料庫的 `descriptions` 判斷哪些語料庫最相關。
- 檢索引擎 (Retrieval Engine)：對選定的 RAG 語料庫執行語意搜尋。
- 推理代理程式 (Reasoning Agent)：評估檢索到的上下文是否足以回答查詢。若不足，它會產生回饋，依據充分上下文感知 (Sufficient Context Awareness, SCA) 觸發另一輪檢索迴圈。詳情請參閱 [SCA 部落格文章](https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/) 與 [研究論文](https://openreview.net/forum?id=Jjr2Odj8DJ)。
- LLM 產生器（適用於 `AskContexts`）：綜整檢索到的上下文，產生最終答案。

![跨語料庫檢索架構](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/rag-engine/images/cross-corpus-retrieval-architecture.png)

### 語料庫的選取方式

當查詢跨多個受 RAG 管理的語料庫執行時，系統必須判斷哪個語料庫含有回答查詢所需的資訊。這是透過**代理式檢索 (Agentic Retrieval)** 達成的：

1. 語料庫對應：系統維護一份可用 RAG 語料庫的對應表，連同其技術說明（在 RAG 語料庫的 `description` 欄位中指定）。
2. 語意比對：策略規劃代理程式（由 Gemini 模型驅動）會將使用者的查詢與可用語料庫的 `descriptions` 進行評估比對。
3. 定向路由：規劃器會產生一份檢索計畫，將查詢的特定部分對應到最相關的語料庫，確保檢索聚焦且有效率，而非天真地搜尋所有語料庫。

## 程式碼範例

下列程式碼範例示範如何使用 RAG 跨語料庫檢索 API。

### AsyncRetrieveContexts API

此程式碼範例示範如何以非同步方式從多個 RAG 語料庫檢索上下文。

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"
RAG_CORPUS_1_ID = "RAG_CORPUS_1_ID"
RAG_CORPUS_2_ID = "RAG_CORPUS_2_ID"

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

# Async retrieve contexts from multiple corpora
# This can be run in an environment like a Colab notebook.
response = await rag.async_retrieve_contexts(
    text="Why is the sky blue?",
    rag_resources=[
        rag.RagResource(
            rag_corpus=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/{RAG_CORPUS_1_ID}",
        ),
        rag.RagResource(
            rag_corpus=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/{RAG_CORPUS_2_ID}",
        ),
    ],
)
print(response)
```

### REST

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="LOCATION"
RAG_CORPUS_1_ID="RAG_CORPUS_1_ID"
RAG_CORPUS_2_ID="RAG_CORPUS_2_ID"
QUERY="Why is the sky blue?"

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}:asyncRetrieveContexts" \
  -d '{
    "query": {
      "text": "'"$QUERY"'"
    },
    "tools": {
      "retrieval": {
        "disable_attribution": false,
        "vertex_rag_store": {
          "rag_resources": {
            "rag_corpus": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_1_ID}"'"
          },
          "rag_resources": {
            "rag_corpus": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_2_ID}"'"
          }
        }
      }
    }
  }'
```

#### 取得作業結果

由於 `AsyncRetrieveContexts` 是長時間執行的作業，您可以使用 `GetOperations` API，以作業 ID 輪詢取得結果。

### Python

> [!NOTE]
> **注意：** 前例所示的高階 Python SDK `rag.async_retrieve_contexts` 會自動等待作業完成。若您需要手動輪詢作業，或擷取先前作業的結果，請使用下列範例。

```python
from google.cloud import aiplatform_v1beta1

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"
OPERATION_ID = "OPERATION_ID"

client = aiplatform_v1beta1.VertexRagServiceClient(
    client_options={"api_endpoint": f"{LOCATION}-aiplatform.googleapis.com"}
)

operation = client.get_operation(
    request={"name": f"projects/{PROJECT_ID}/locations/{LOCATION}/operations/{OPERATION_ID}"}
)

if operation.done:
    print(operation.response)
else:
    print("Operation is still running")
```

### REST

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="LOCATION"
OPERATION_ID="OPERATION_ID"

curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/operations/${OPERATION_ID}"
```

### AskContexts API

此程式碼範例示範如何以同步方式搜尋多個 RAG 語料庫，直接產生答案。

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"
RAG_CORPUS_1_ID = "RAG_CORPUS_1_ID"
RAG_CORPUS_2_ID = "RAG_CORPUS_2_ID"

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

# Ask contexts from multiple corpora
response = rag.ask_contexts(
    text="Why is the sky blue?",
    rag_resources=[
        rag.RagResource(
            rag_corpus=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/{RAG_CORPUS_1_ID}",
        ),
        rag.RagResource(
            rag_corpus=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/{RAG_CORPUS_2_ID}",
        ),
    ],
)
print(response)
```

### REST

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="LOCATION"
RAG_CORPUS_1_ID="RAG_CORPUS_1_ID"
RAG_CORPUS_2_ID="RAG_CORPUS_2_ID"
QUERY="Why is the sky blue?"

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}:askContexts" \
  -d '{
    "query": {
      "text": "'"$QUERY"'"
    },
    "tools": {
      "retrieval": {
        "disable_attribution": false,
        "vertex_rag_store": {
          "rag_resources": {
            "rag_corpus": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_1_ID}"'"
          },
          "rag_resources": {
            "rag_corpus": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_2_ID}"'"
          }
        }
      }
    }
  }'
```

## 後續步驟

- 如要進一步瞭解 RAG API，請參閱 [RAG Engine API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api)。
- 如要進一步瞭解 RAG 的回應，請參閱 [RAG Engine 的檢索與產生輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-output-explained.md.txt)。
- 如要瞭解 RAG Engine，請參閱 [RAG Engine 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)。
