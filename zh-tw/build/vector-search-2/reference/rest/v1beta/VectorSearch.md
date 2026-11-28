---
title: "VectorSearch"
original_title: "VectorSearch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/VectorSearch"
lastmod: "2026-06-09T17:56:22+00:00"
---

# VectorSearch

定義使用查詢向量進行的搜尋作業。

| JSON representation |
|---|
| ``` { "searchField": string, "filter": { object }, "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields`) }, "searchHint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchHint`) }, "distanceMetric": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#DistanceMetric`), // Union field `vector_type` can be only one of the following: "vector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DenseVector`) }, "sparseVector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#SparseVector`) } // End of list of possible types for union field `vector_type`. "topK": integer } ``` |

| Fields ||
|---|---|
| `searchField` | `string` 必填。要搜尋的向量欄位。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 {"genre": {"$eq": "sci-fi"}}，以 google.protobuf.Struct 表示。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields`)`` 選填。指定要傳回哪些欄位的遮罩。 |
| `searchHint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchHint`)`` 選填。設定搜尋提示。若未指定策略，服務會在有可用索引時使用索引，否則改用預設的 KNN 搜尋。 |
| `distanceMetric` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#DistanceMetric`)`` 選填。KNN 搜尋要使用的距離度量。若未指定，預設使用 DOT_PRODUCT。 |
| Union field `vector_type`. Specifies the type of vector to use for the query. `vector_type` can be only one of the following: ||
| `vector` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DenseVector`)`` 查詢用的稠密向量。 |
| `sparseVector` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#SparseVector`)`` 查詢用的稀疏向量。 |
| `topK` | `integer` 選填。要傳回的最近鄰居數量。 |
