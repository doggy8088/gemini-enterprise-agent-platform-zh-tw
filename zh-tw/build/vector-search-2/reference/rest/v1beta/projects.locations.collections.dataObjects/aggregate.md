---
title: "方法：projects.locations.collections.dataObjects.aggregate"
original_title: "Method: projects.locations.collections.dataObjects.aggregate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/aggregate"
lastmod: "2026-06-09T17:56:58+00:00"
---

# 方法：projects.locations.collections.dataObjects.aggregate

彙總資料物件。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:aggregate`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。要查詢的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}` |

### 請求主體

請求主體包含具有以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "filter": { object }, "aggregate": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/aggregate#AggregationMethod`) } ``` |

| 欄位 ||
|---|---|
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 {"genre": {"$eq": "sci-fi"}}，以 google.protobuf.Struct 表示。 |
| `aggregate` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/aggregate#AggregationMethod`)`` 必填。要套用至查詢的彙總方法。 |

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/aggregate#google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects` 的回應訊息。

若成功，回應主體將包含具有以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "aggregateResults": [ { object } ] } ``` |

| 欄位 ||
|---|---|
| `aggregateResults[]` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 僅供輸出。查詢的彙總結果。 |

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.query`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## AggregationMethod

彙總方法。

| Enums ||
|---|---|
| `AGGREGATION_METHOD_UNSPECIFIED` | 不應使用。 |
| `COUNT` | 計算符合篩選條件的資料物件數量。 |
