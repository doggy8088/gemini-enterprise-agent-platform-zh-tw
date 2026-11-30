---
title: "方法：projects.locations.tensorboards.experiments.runs.timeSeries.read"
original_title: "Method: projects.locations.tensorboards.experiments.runs.timeSeries.read"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/read"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.runs.timeSeries.read

讀取 TensorboardTimeSeries 的資料。預設情況下，若儲存的資料點數量少於 1000，會傳回所有資料。否則，會從此時間序列中隨機選取 1000 個資料點並傳回。此值可透過變更 maxDataPoints 來調整，但不得大於 10k。

### 端點

get `https://{service-endpoint}/v1beta1/{tensorboardTimeSeries}:read`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`tensorboardTimeSeries` `string` 必填。要讀取資料的 TensorboardTimeSeries 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{timeSeries}`

### 查詢參數

`maxDataPoints` `integer` 要傳回的 TensorboardTimeSeries 資料數量上限。

此值應為正整數。此值可設為 -1 以傳回所有資料。
`filter` `string` 讀取符合篩選器運算式的 TensorboardTimeSeries 資料。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/read#google.cloud.aiplatform.v1beta1.TensorboardService.ReadTensorboardTimeSeriesData` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `timeSeriesData` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesData`)`` 傳回的時間序列資料。

| JSON 表示法 |
|---|
| ``` { "timeSeriesData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesData`) } } ``` |

### IAM 權限

在 `tensorboardTimeSeries` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardTimeSeries.read`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。