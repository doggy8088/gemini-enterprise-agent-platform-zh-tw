---
title: "列出已儲存的查詢"
original_title: "list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.savedQueries/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.datasets.savedQueries.list

列出資料集中的已儲存查詢。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/savedQueries`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出已儲存查詢的 Dataset 資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`

### 查詢參數

`filter` `string` 標準清單篩選條件。
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以半形逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。
`orderBy` `string` 以半形逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後面加上 "desc" 表示遞減排序。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.savedQueries/list#google.cloud.aiplatform.v1beta1.DatasetService.ListSavedQueries` 的回應訊息。

若成功，回應主體包含具有下列結構的資料：
欄位 `savedQueries[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#SavedQuery`)`` 符合請求中指定篩選條件的已儲存查詢清單。
`nextPageToken` `string` 標準清單下一頁 token。

| JSON 表示法 |
|---|
| ``` { "savedQueries": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#SavedQuery`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.datasets.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
