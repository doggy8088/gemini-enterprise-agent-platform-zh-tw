---
title: "方法：projects.locations.tensorboards.experiments.runs.list"
original_title: "Method: projects.locations.tensorboards.experiments.runs.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.runs.list

列出 Location 中的 TensorboardRuns。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/runs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 TensorboardRuns 的 TensorboardExperiment 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}`

### 查詢參數

`filter` `string` 列出符合篩選器運算式的 TensorboardRun。
`pageSize` `integer` 要傳回的 TensorboardRun 數量上限。服務傳回的數量可能少於此值。若未指定，最多傳回 50 個 TensorboardRun。最大值為 1000；超過 1000 的值會被強制設為 1000。
`pageToken` `string` 從前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/list#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboardRuns` 呼叫收到的頁面 token。提供此 token 以擷取下一頁。

分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/list#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboardRuns` 的所有其他參數，都必須與提供頁面 token 的呼叫相符。
`orderBy` `string` 用來排序清單的欄位。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/list#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboardRuns` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `tensorboardRuns[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs#TensorboardRun`)`` 符合請求的 TensorboardRun。
`nextPageToken` `string` token，可傳送至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/list#body.QUERY_PARAMETERS.page_token` 以擷取下一頁。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "tensorboardRuns": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs#TensorboardRun`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardRuns.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。