---
title: "方法：projects.locations.datasets.dataItems.list"
original_title: "Method: projects.locations.datasets.dataItems.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.dataItems/list"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**： projects.locations.datasets.dataItems.list

列出資料集中的 DataItem。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/dataItems`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`parent` `string` 必填。要列出 DataItem 的資料集資源名稱。格式： `projects/{project}/locations/{location}/datasets/{dataset}`

### 查詢參數

`filter` `string` 標準清單篩選條件。
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是一份以逗號分隔的完整欄位名稱清單。範例： `"user.displayName,photo"`.
`orderBy` `string` 一份以逗號分隔的欄位清單，用於指定排序方式，依遞增順序排序。在欄位名稱後加上「desc」表示遞減排序。

### 請求主體

請求主體必須為空。

### 回應主體

針對 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.dataItems/list#google.cloud.aiplatform.v1beta1.DatasetService.ListDataItems` 的回應訊息。

如果成功，回應主體包含下列結構的資料：
欄位 `dataItems[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DataItem`)`` 符合請求中指定篩選條件的 DataItem 清單。
`nextPageToken` `string` 標準清單下一頁 token。

| JSON 表示法 |
|---|
| ``` { "dataItems": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DataItem`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.dataItems.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。