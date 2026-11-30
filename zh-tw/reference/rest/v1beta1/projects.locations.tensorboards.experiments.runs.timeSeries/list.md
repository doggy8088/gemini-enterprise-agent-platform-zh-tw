---
title: "方法：projects.locations.tensorboards.experiments.runs.timeSeries.list"
original_title: "Method: projects.locations.tensorboards.experiments.runs.timeSeries.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.runs.timeSeries.list

列出 Location 中的 TensorboardTimeSeries。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/timeSeries`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 TensorboardTimeSeries 的 TensorboardRun 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}`

### 查詢參數

`filter` `string` 列出符合篩選器運算式的 TensorboardTimeSeries。
`pageSize` `integer` 要傳回的 TensorboardTimeSeries 數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 50 個 TensorboardTimeSeries。最大值為 1000；超過 1000 的值會強制設為 1000。
`pageToken` `string` 頁面 token，取自前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/list#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboardTimeSeries` 呼叫。請提供此 token 以擷取後續頁面。

分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/list#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboardTimeSeries` 的所有其他參數必須與提供頁面 token 的呼叫一致。
`orderBy` `string` 用來排序清單的欄位。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/list#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboardTimeSeries` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `tensorboardTimeSeries[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#TensorboardTimeSeries`)`` 符合請求的 TensorboardTimeSeries。
`nextPageToken` `string` 可傳送至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/list#body.QUERY_PARAMETERS.page_token` 以擷取下一頁的 token。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "tensorboardTimeSeries": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#TensorboardTimeSeries`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardTimeSeries.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。