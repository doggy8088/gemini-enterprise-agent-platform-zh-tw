---
title: "擷取上下文"
original_title: "Retrieve Contexts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts"
lastmod: "2026-07-30T18:17:57+00:00"
---

## Tool: `retrieve_contexts`

從指定的 RAG Engine Corpus 中，透過相似度搜尋，為指定的查詢擷取相關上下文。

**參數** \* `parent`：父項資源，格式為 `projects/{project}/locations/{location}`。 \* `query`：要搜尋的查詢。 \* `query.text`：要搜尋的查詢文字。 \* `query.rag_retrieval_config`：查詢要使用的 RAG 擷取設定。 \* `query.rag_retrieval_config.top_k`：要擷取的上下文數量。 \* `query.rag_retrieval_config.filter`：查詢要使用的篩選設定。 \* `query.rag_retrieval_config.filter.vector_distance_threshold`：查詢要使用的向量距離門檻。 \* `vertex_rag_store`：查詢要使用的 RAG 存放區。 \* `vertex_rag_store.rag_resources`：查詢要使用的 RAG 資源清單。 \* `vertex_rag_store.rag_resources.rag_corpus`：查詢要使用的 RAG 語料庫。

下列範例示範如何使用 `curl` 呼叫 `retrieve_contexts` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "retrieve_contexts", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`VertexRagService.RetrieveContexts` 的請求訊息。

### RetrieveContextsRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "query": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.RagQuery`) }, // Union field `data_source` can be only one of the following: "vertexRagStore": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.VertexRagStore`) } // End of list of possible types for union field `data_source`. } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。 要從中擷取 RagContexts 的位置資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。 |
| `query` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.RagQuery`)`` 必填。 單一 RAG 擷取查詢。 |
| Union field `data_source`。要擷取上下文的資料來源。`data_source` 只能是下列其中之一： ||
| `vertexRagStore` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.VertexRagStore`)`` Vertex RagStore 的資料來源。 |

### VertexRagStore

| JSON 表示法 |
|---|
| ``` { "ragResources": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.RagResource`) } ], // Union field `_vector_distance_threshold` can be only one of the following: "vectorDistanceThreshold": number // End of list of possible types for union field `_vector_distance_threshold`. } ``` |

| 欄位 ||
|---|---|
| `ragResources[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.RagResource`)`` 選填。 RAG 來源的表示法。可用來僅指定語料庫或 RAG 檔案。目前僅支援一個語料庫，或來自同一個語料庫的多個檔案。日後可能會開放支援多個語料庫。 |
| Union field `_vector_distance_threshold`。  `_vector_distance_threshold` 只能是下列其中之一： ||
| `vectorDistanceThreshold (deprecated)` | `number` > [!WARNING] > 此項目已淘汰！選填。僅傳回向量距離小於門檻的上下文。 |

### RagResource

| JSON 表示法 |
|---|
| ``` { "ragCorpus": string, "ragFileIds": [ string ] } ``` |

| 欄位 ||
|---|---|
| `ragCorpus` | `string` 選填。 RagCorpora 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `ragFileIds[]` | `string` 選填。rag_file_id。檔案應位於 rag_corpus 欄位中設定的同一個 rag_corpus 內。 |

### RagQuery

| JSON 表示法 |
|---|
| ``` { "ragRetrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.RagRetrievalConfig`) }, // Union field `query` can be only one of the following: "text": string // End of list of possible types for union field `query`. } ``` |

| 欄位 ||
|---|---|
| `ragRetrievalConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.RagRetrievalConfig`)`` 選填。 查詢的擷取設定。 |
| Union field `query`。 要擷取上下文的查詢。目前僅支援文字查詢。 `query` 只能是下列其中之一： ||
| `text` | `string` 選填。 用於取得相關上下文的文字格式查詢。 |

### RagRetrievalConfig

| JSON 表示法 |
|---|
| ``` { "topK": integer, "filter": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.Filter`) }, "ranking": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.Ranking`) } } ``` |

| 欄位 ||
|---|---|
| `topK` | `integer` 選填。 要擷取的上下文數量。 |
| `filter` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.Filter`)`` 選填。 篩選器的設定。 |
| `ranking` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.Ranking`)`` 選填。 排名與重新排名的設定。 |

### Filter

| JSON 表示法 |
|---|
| ``` { "metadataFilter": string, // Union field `vector_db_threshold` can be only one of the following: "vectorDistanceThreshold": number, "vectorSimilarityThreshold": number // End of list of possible types for union field `vector_db_threshold`. } ``` |

| 欄位 ||
|---|---|
| `metadataFilter` | `string` 選填。 用於中繼資料篩選的字串。 |
| Union field `vector_db_threshold`。 根據向量距離或向量相似度，篩選從向量資料庫擷取的上下文。 `vector_db_threshold` 只能是下列其中之一： ||
| `vectorDistanceThreshold` | `number` 選填。 僅傳回向量距離小於門檻的上下文。 |
| `vectorSimilarityThreshold` | `number` 選填。 僅傳回向量相似度大於門檻的上下文。 |

### Ranking

| JSON 表示法 |
|---|
| ``` { // Union field `ranking_config` can be only one of the following: "rankService": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.RankService`) }, "llmRanker": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.LlmRanker`) } // End of list of possible types for union field `ranking_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `ranking_config`。 排名的設定選項。目前僅支援 Rank Service。 `ranking_config` 只能是下列其中之一： ||
| `rankService` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.RankService`)`` 選填。 Rank Service 的設定。 |
| `llmRanker` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Input.Schema.LlmRanker`)`` 選填。 LlmRanker 的設定。 |

### RankService

| JSON 表示法 |
|---|
| ``` { // Union field `_model_name` can be only one of the following: "modelName": string // End of list of possible types for union field `_model_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_name`。  `_model_name` 只能是下列其中之一： ||
| `modelName` | `string` 選填。 排名服務的模型名稱。格式：`semantic-ranker-512@latest` |

### LlmRanker

| JSON 表示法 |
|---|
| ``` { // Union field `_model_name` can be only one of the following: "modelName": string // End of list of possible types for union field `_model_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_name`。  `_model_name` 只能是下列其中之一： ||
| `modelName` | `string` 選填。 用於排名的模型名稱。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models)。 |

## 輸出結構描述

`VertexRagService.RetrieveContexts` 的回應訊息。

### RetrieveContextsResponse

| JSON 表示法 |
|---|
| ``` { "contexts": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Output.Schema.RagContexts`) } } ``` |

| 欄位 ||
|---|---|
| `contexts` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Output.Schema.RagContexts`)`` 查詢的上下文。 |

### RagContexts

| JSON 表示法 |
|---|
| ``` { "contexts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Output.Schema.Context`) } ] } ``` |

| 欄位 ||
|---|---|
| `contexts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Output.Schema.Context`)`` 其所有上下文。 |

### Context

| JSON 表示法 |
|---|
| ``` { "sourceUri": string, "sourceDisplayName": string, "text": string, "chunk": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Output.Schema.RagChunk`) }, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| `sourceUri` | `string` 如果檔案是從 Cloud Storage 或 Google Drive 匯入，source_uri 會是 Cloud Storage 或 Google Drive 中的原始檔案 URI；如果檔案是上傳的，source_uri 會是檔案顯示名稱。 |
| `sourceDisplayName` | `string` 檔案顯示名稱。 |
| `text` | `string` 文字區塊。 |
| `chunk` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Output.Schema.RagChunk`)`` 擷取區塊的上下文。 |
| Union field `_score`。  `_score` 只能是下列其中之一： ||
| `score` | `number` 根據底層向量資料庫與所選的度量類型，分數可以是查詢與上下文之間的距離或相似度，其範圍取決於度量類型。例如，如果度量類型為 COSINE_DISTANCE，分數代表查詢與上下文之間的距離。距離越大，上下文與查詢的相關性越低。範圍為 \[0, 2\]，0 表示最相關，2 表示最不相關。 |

### RagChunk

| JSON 表示法 |
|---|
| ``` { "text": string, // Union field `_page_span` can be only one of the following: "pageSpan": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Output.Schema.PageSpan`) } // End of list of possible types for union field `_page_span`. } ``` |

| 欄位 ||
|---|---|
| `text` | `string` 區塊的內容。 |
| Union field `_page_span`。  `_page_span` 只能是下列其中之一： ||
| `pageSpan` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/retrieve_contexts#Output.Schema.PageSpan`)`` 如果有填入，代表區塊在文件中的開始與結束位置。 |

### PageSpan

| JSON 表示法 |
|---|
| ``` { "firstPage": integer, "lastPage": integer } ``` |

| 欄位 ||
|---|---|
| `firstPage` | `integer` 區塊在文件中開始的頁面。包含該頁。從 1 開始編號。 |
| `lastPage` | `integer` 區塊在文件中結束的頁面。包含該頁。從 1 開始編號。 |

### 工具註解

Destructive Hint: ❌ \| Idempotent Hint: ✅ \| Read Only Hint: ✅ \| Open World Hint: ❌