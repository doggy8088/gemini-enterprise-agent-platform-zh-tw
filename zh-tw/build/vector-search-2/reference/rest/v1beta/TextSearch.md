---
title: "TextSearch"
original_title: "TextSearch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/TextSearch"
lastmod: "2026-06-09T17:56:22+00:00"
---

# TextSearch

定義文字搜尋作業。

| JSON 表示法 |
|---|
| ``` { "searchText": string, "dataFieldNames": [ string ], "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields`) }, "filter": { object }, "topK": integer } ``` |

| 欄位 ||
|---|---|
| `searchText` | `string` 必填。查詢文字。 |
| `dataFieldNames[]` | `string` 必填。要搜尋的資料欄位名稱。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields`)`` 選填。要在搜尋結果中傳回的欄位。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 `{"genre": {"$eq": "sci-fi"}}`，以 `google.protobuf.Struct` 表示。 |
| `topK` | `integer` 選填。要傳回的結果數量。 |
