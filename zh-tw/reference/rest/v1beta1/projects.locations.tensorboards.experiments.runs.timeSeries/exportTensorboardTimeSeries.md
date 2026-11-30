---
title: "方法：projects.locations.tensorboards.experiments.runs.timeSeries.exportTensorboardTimeSeries"
original_title: "Method: projects.locations.tensorboards.experiments.runs.timeSeries.exportTensorboardTimeSeries"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/exportTensorboardTimeSeries"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.runs.timeSeries.exportTensorboardTimeSeries

匯出 TensorboardTimeSeries 的資料。data 會以分頁回應的形式傳回。

### 端點

post `https://{service-endpoint}/v1beta1/{tensorboardTimeSeries}:exportTensorboardTimeSeries`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`tensorboardTimeSeries` `string` 必填。要從中匯出資料的 TensorboardTimeSeries 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{timeSeries}`

### 請求主體

請求主體包含具有下列結構的資料：
欄位 `filter` `string` 匯出符合篩選運算式的 TensorboardTimeSeries 資料。
`pageSize` `integer` 每頁要傳回的資料點數量上限。預設 pageSize 為 1000。值必須介於 1 到 10000 之間。超過 10000 的值會強制設為 10000。
`pageToken` `string` 頁面 token，取自先前 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/exportTensorboardTimeSeries#google.cloud.aiplatform.v1beta1.TensorboardService.ExportTensorboardTimeSeriesData` 呼叫。提供此 token 以擷取後續頁面。

進行分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/exportTensorboardTimeSeries#google.cloud.aiplatform.v1beta1.TensorboardService.ExportTensorboardTimeSeriesData` 的所有其他參數都必須與提供頁面 token 的呼叫相符。
`orderBy` `string` 用來排序 TensorboardTimeSeries 資料的欄位。根據預設，TensorboardTimeSeries 的資料會以偽隨機順序傳回。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/exportTensorboardTimeSeries#google.cloud.aiplatform.v1beta1.TensorboardService.ExportTensorboardTimeSeriesData` 的回應訊息。

若成功，回應主體包含具有下列結構的資料：
欄位 `timeSeriesDataPoints[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint`)`` 傳回的時間序列資料點。
`nextPageToken` `string` 一個 token，可透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/exportTensorboardTimeSeries#body.request_body.FIELDS.page_token` 傳送以擷取下一頁。如果省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "timeSeriesDataPoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `tensorboardTimeSeries` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardTimeSeries.read`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。