---
title: "方法：projects.locations.collections.dataObjects.aggregate"
original_title: "Method: projects.locations.collections.dataObjects.aggregate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/aggregate"
lastmod: "2026-06-09T17:56:50+00:00"
---

# 方法：projects.locations.collections.dataObjects.aggregate

彙總資料物件。

### HTTP request

`POST https://vectorsearch.googleapis.com/v1/{parent}/dataObjects:aggregate`

### Path parameters

| Parameters ||
|---|---|
| `parent` | `string` 必填。要查詢的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}` |

### Request body

請求主體包含下列結構的資料：

| JSON representation |
|---|
| ``` { "filter": { object }, "aggregate": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/aggregate#AggregationMethod`) } ``` |

| Fields ||
|---|---|
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 {"genre": {"$eq": "sci-fi"}}，以 google.protobuf.Struct 表示。 |
| `aggregate` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/aggregate#AggregationMethod`)`` 必填。要套用至查詢的彙總方法。 |

### Response body

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/aggregate#google.cloud.vectorsearch.v1.DataObjectSearchService.AggregateDataObjects` 的回應訊息。

若成功，回應主體包含下列結構的資料：

| JSON representation |
|---|
| ``` { "aggregateResults": [ { object } ] } ``` |

| Fields ||
|---|---|
| `aggregateResults[]` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 僅供輸出。查詢的彙總結果。 |

### Authorization scopes

需要下列 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱 [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM Permissions

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.query`

詳情請參閱 [IAM documentation](https://cloud.google.com/iam/docs)。

## AggregationMethod

彙總方法。

| Enums ||
|---|---|
| `AGGREGATION_METHOD_UNSPECIFIED` | 不應使用。 |
| `COUNT` | 計算符合篩選條件的資料物件數量。 |
