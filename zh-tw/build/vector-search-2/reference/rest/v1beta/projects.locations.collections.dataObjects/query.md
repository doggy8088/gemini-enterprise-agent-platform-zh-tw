---
title: "方法：projects.locations.collections.dataObjects.query"
original_title: "Method: projects.locations.collections.dataObjects.query"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/query"
lastmod: "2026-06-09T17:56:50+00:00"
---

# 方法：projects.locations.collections.dataObjects.query

查詢資料物件。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:query`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。要查詢的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}` |

### 請求主體

請求主體包含以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "filter": { object }, "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields`) }, "pageSize": integer, "pageToken": string } ``` |

| 欄位 ||
|---|---|
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 {"genre": {"$eq": "sci-fi"}}，以 google.protobuf.Struct 表示。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields`)`` 選填。指定要傳回哪些欄位的遮罩。 |
| `pageSize` | `integer` 選填。標準清單頁面大小。預設值為 100。最大值為 1000；超過 1000 的值將強制轉換為 1000。 |
| `pageToken` | `string` 選填。標準清單頁面 token。通常透過上一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/query#body.QueryDataObjectsResponse.FIELDS.next_page_token` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/query#google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects` 呼叫取得。 |

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/query#google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects` 的回應訊息。

若成功，回應主體將包含以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "dataObjects": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `dataObjects[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject`)`` 僅供輸出。符合查詢條件的 dataObjects 清單。 |
| `nextPageToken` | `string` 僅供輸出。用於擷取下一頁結果的 token。將其傳入 \[DataObjectSearchService.QueryDataObjectsRequest.page_token\]\[\] 即可取得該頁。 |

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.query`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
