---
title: "方法：projects.locations.tensorboards.list"
original_title: "Method: projects.locations.tensorboards.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.tensorboards.list

列出位置中的 Tensorboard。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/tensorboards`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 Tensorboard 的位置資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 列出符合篩選器運算式的 Tensorboard。
`pageSize` `integer` 要傳回的 Tensorboard 數量上限。服務傳回的數量可能會少於這個值。若未指定，最多傳回 100 個 Tensorboard。最大值為 100；超過 100 的值會強制轉換為 100。
`pageToken` `string` 頁面 token，取自先前的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/list#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboards` 呼叫。請提供此 token 以擷取後續頁面。

進行分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/list#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboards` 的所有其他參數都必須與提供頁面 token 的呼叫相符。
`orderBy` `string` 用於排序清單的欄位。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/list#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboards` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `tensorboards[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards#Tensorboard`)`` 符合請求的 Tensorboard。
`nextPageToken` `string` 一個 token，可透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/list#body.QUERY_PARAMETERS.page_token` 傳送以擷取下一頁。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "tensorboards": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards#Tensorboard`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboards.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
