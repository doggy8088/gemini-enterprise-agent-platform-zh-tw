---
title: "方法：reference/rest/v1beta1/projects.locations.models.evaluations.slices/list"
original_title: "Method: reference/rest/v1beta1/projects.locations.models.evaluations.slices/list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/list"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.models.evaluations.slices.list

列出 ModelEvaluation 中的 ModelEvaluationSlices。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/slices`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 ModelEvaluationSlices 的 ModelEvaluation 資源名稱。格式：`projects/{project}/locations/{location}/models/{model}/evaluations/{evaluation}`

### 查詢參數

`filter` `string` 標準清單篩選條件。

- `slice.dimension`：支援 =。
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。通常透過上一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/list#google.cloud.aiplatform.v1beta1.ModelService.ListModelEvaluationSlices` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/list#body.ListModelEvaluationSlicesResponse.FIELDS.next_page_token` 取得。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/list#google.cloud.aiplatform.v1beta1.ModelService.ListModelEvaluationSlices` 的回應訊息。

若成功，回應主體包含具有以下結構的資料：
欄位 `modelEvaluationSlices[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices#ModelEvaluationSlice`)`` 所請求頁面中的 ModelEvaluations 清單。
`nextPageToken` `string` 用於擷取下一頁結果的 token。將其傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "modelEvaluationSlices": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices#ModelEvaluationSlice`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelEvaluationSlices.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
