---
title: "方法：projects.locations.collections.dataObjects.batchSearch"
original_title: "Method: projects.locations.collections.dataObjects.batchSearch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch"
lastmod: "2026-06-09T17:56:40+00:00"
---

# 方法：projects.locations.collections.dataObjects.batchSearch

批次搜尋資料物件。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:batchSearch`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。要搜尋的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}` |

### 請求主體

請求主體包含具有以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "searches": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#Search`) } ], "combine": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#CombineResultsOptions`) } } ``` |

| 欄位 ||
|---|---|
| `searches[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#Search`)`` 必填。要平行執行的搜尋請求清單。 |
| `combine` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#CombineResultsOptions`)`` 選填。合併批次搜尋作業結果的選項。 |

### 回應主體

批次搜尋作業的回應。

若成功，回應主體將包含具有以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "results": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse`) } ] } ``` |

| 欄位 ||
|---|---|
| `results[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse`)`` 僅供輸出。搜尋回應清單，與批次中的每個請求一一對應。若使用 ranker，則傳回單一經排名的結果清單。 |

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.search`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## Search

批次作業中的單一搜尋請求。

| JSON 表示法 |
|---|
| ``` { // Union field `search_type` can be only one of the following: "vectorSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/VectorSearch`) }, "semanticSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SemanticSearch`) }, "textSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/TextSearch`) } // End of list of possible types for union field `search_type`. } ``` |

| 欄位 ||
|---|---|
| 聯合欄位 `search_type`。要執行的搜尋類型。`search_type` 只能是下列其中之一： ||
| `vectorSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/VectorSearch`)`` 以向量為基礎的搜尋。 |
| `semanticSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SemanticSearch`)`` 語意搜尋。 |
| `textSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/TextSearch`)`` 文字搜尋作業。 |

## CombineResultsOptions

合併批次搜尋作業結果的選項。

| JSON 表示法 |
|---|
| ``` { "ranker": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#Ranker`) }, "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields`) }, "topK": integer } ``` |

| 欄位 ||
|---|---|
| `ranker` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#Ranker`)`` 必填。用於合併結果的 ranker。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields`)`` 選填。指定要傳回哪些欄位的遮罩。 |
| `topK` | `integer` 選填。要傳回的結果數量。若未設定，將使用預設值。 |

## Ranker

定義用於合併多個搜尋結果的 ranker。

| JSON 表示法 |
|---|
| ``` { // Union field `ranker` can be only one of the following: "rrf": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#ReciprocalRankFusion`) } // End of list of possible types for union field `ranker`. // Union field `reranker` can be only one of the following: "vertexRanker": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#VertexRanker`) } // End of list of possible types for union field `reranker`. } ``` |

| 欄位 ||
|---|---|
| 聯合欄位 `ranker`。要使用的排名方法。`ranker` 只能是下列其中之一： ||
| `rrf` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#ReciprocalRankFusion`)`` Reciprocal Rank Fusion 排名。 |
| 聯合欄位 `reranker`。用於對 ranker 合併後的結果進行最終排名的 reranker。`reranker` 只能是下列其中之一： ||
| `vertexRanker` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#VertexRanker`)`` 選填。Vertex AI 排名。 |

## ReciprocalRankFusion

定義用於結果排名的 Reciprocal Rank Fusion (RRF) 演算法。

| JSON 表示法 |
|---|
| ``` { "weights": [ number ] } ``` |

| 欄位 ||
|---|---|
| `weights[]` | `number` 必填。融合期間要套用至每個搜尋結果集的權重。 |

## VertexRanker

定義使用 Vertex AI 排名服務的 ranker。詳情請參閱 <https://cloud.google.com/generative-ai-app-builder/docs/ranking>。

| JSON 表示法 |
|---|
| ``` { "model": string, "topN": integer, // Union field `record_spec` can be only one of the following: "textRecordSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#TextRecordSpec`) } // End of list of possible types for union field `record_spec`. } ``` |

| 欄位 ||
|---|---|
| `model` | `string` 必填。用於文件排名的模型。可用模型清單說明於 <https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking#models>。目前僅支援 `semantic-ranker-fast@latest`。 |
| `topN` | `integer` 必填。要處理以進行排名的文件數量。 |
| 聯合欄位 `record_spec`。排名的記錄規格。至少必須設定一個記錄規格。`record_spec` 只能是下列其中之一： ||
| `textRecordSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch#TextRecordSpec`)`` 文字搜尋的記錄規格。 |

## TextRecordSpec

文字搜尋的記錄規格。

| JSON 表示法 |
|---|
| ``` { "query": string, "titleTemplate": string, "contentTemplate": string } ``` |

| 欄位 ||
|---|---|
| `query` | `string` 必填。用於對記錄進行排名與評分的查詢。 |
| `titleTemplate` | `string` 選填。用於產生記錄標題的範本。 |
| `contentTemplate` | `string` 選填。用於產生記錄內容的範本。 |
