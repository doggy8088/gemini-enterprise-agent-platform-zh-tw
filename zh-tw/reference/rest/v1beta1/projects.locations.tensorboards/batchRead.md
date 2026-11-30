---
title: "方法：projects.locations.tensorboards.batchRead"
original_title: "Method: projects.locations.tensorboards.batchRead"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/batchRead"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.tensorboards.batchRead

讀取多個 TensorboardTimeSeries 的資料。純量的資料點數量上限為 1000，張量與 Blob 參照為 100。若儲存的資料點數量少於上限，會傳回全部資料。否則，會從此時間序列隨機選取上限數量的資料點並傳回。

### 端點

get `https://{service-endpoint}/v1beta1/{tensorboard}:batchRead`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`tensorboard` `string` 必填。內含要讀取資料的 TensorboardTimeSeries 的 Tensorboard 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}`。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/batchRead#body.QUERY_PARAMETERS.time_series` 參照的 TensorboardTimeSeries 必須是此 Tensorboard 的子資源。

### 查詢參數

`timeSeries[]` `string` 必填。要讀取資料的 TensorboardTimeSeries 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{timeSeries}`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/batchRead#google.cloud.aiplatform.v1beta1.TensorboardService.BatchReadTensorboardTimeSeriesData` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `timeSeriesData[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesData`)`` 傳回的時間序列資料。

| JSON 表示法 |
|---|
| ``` { "timeSeriesData": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesData`) } ] } ``` |

### IAM 權限

在 `tensorboard` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardTimeSeries.batchRead`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
