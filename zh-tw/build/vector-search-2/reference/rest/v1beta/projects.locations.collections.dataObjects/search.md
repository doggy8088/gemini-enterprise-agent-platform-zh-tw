---
title: "方法：projects.locations.collections.dataObjects.search"
original_title: "Method: projects.locations.collections.dataObjects.search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/search"
lastmod: "2026-06-09T17:57:20+00:00"
---

# 方法：projects.locations.collections.dataObjects.search

搜尋資料物件。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:search`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。要搜尋的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}` |

### 請求主體

請求主體包含以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "pageSize": integer, "pageToken": string, // Union field `search_type` can be only one of the following: "vectorSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/VectorSearch`) }, "semanticSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SemanticSearch`) }, "textSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/TextSearch`) } // End of list of possible types for union field `search_type`. } ``` |

| 欄位 ||
|---|---|
| `pageSize` | `integer` 選填。標準清單頁面大小。僅支援 KNN。若未設定，最多傳回 search_type.top_k 筆結果。最大值為 1000；超過 1000 的值將強制轉換為 1000。 |
| `pageToken` | `string` 選填。標準清單頁面 token。通常透過上一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse#FIELDS.next_page_token` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/search#google.cloud.vectorsearch.v1beta.DataObjectSearchService.SearchDataObjects` 呼叫取得。 |
| Union field `search_type`。要搜尋的查詢。`search_type` 只能是下列其中之一： ||
| `vectorSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/VectorSearch`)`` 向量搜尋作業。 |
| `semanticSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SemanticSearch`)`` 語意搜尋作業。 |
| `textSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/TextSearch`)`` 選填。文字搜尋作業。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse` 的執行個體。

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.search`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
