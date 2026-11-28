---
title: "SemanticSearch"
original_title: "SemanticSearch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SemanticSearch"
lastmod: "2026-06-09T17:56:45+00:00"
---

# SemanticSearch

定義語意搜尋作業。

| JSON 表示法 |
|---|
| ``` { "searchText": string, "searchField": string, "taskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#EmbeddingTaskType`), "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields`) }, "filter": { object }, "searchHint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchHint`) }, "topK": integer } ``` |

| 欄位 ||
|---|---|
| `searchText` | `string` 必填。查詢文字，會依照集合設定中指定的嵌入模型產生 embedding。 |
| `searchField` | `string` 必填。要搜尋的向量欄位。 |
| `taskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#EmbeddingTaskType`)`` 必填。查詢 embedding 的任務類型。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields`)`` 選填。要在搜尋結果中傳回的欄位。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 {"genre": {"$eq": "sci-fi"}}，以 google.protobuf.Struct 表示。 |
| `searchHint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchHint`)`` 選填。設定搜尋提示。若未指定策略，服務會在有可用索引時使用索引，否則改用 KNN 搜尋。 |
| `topK` | `integer` 選填。要傳回的資料物件數量。 |
