---
title: "方法：projects.locations.tensorboards.experiments.batchCreate"
original_title: "Method: projects.locations.tensorboards.experiments.batchCreate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/batchCreate"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.batchCreate

批次建立屬於 TensorboardExperiment 的 TensorboardTimeSeries。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}:batchCreate`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 TensorboardTimeSeries 的 TensorboardExperiment 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` CreateTensorboardTimeSeriesRequest 訊息中 parent 欄位參照的 TensorboardRuns 必須是此 TensorboardExperiment 的子資源。

### 請求主體

請求主體包含下列結構的資料：
欄位 `requests[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/batchCreate#CreateTensorboardTimeSeriesRequest`)`` 必填。指定要建立的 TensorboardTimeSeries 的請求訊息。一個批次最多可建立 1000 個 TensorboardTimeSeries。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/batchCreate#google.cloud.aiplatform.v1beta1.TensorboardService.BatchCreateTensorboardTimeSeries` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `tensorboardTimeSeries[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#TensorboardTimeSeries`)`` 已建立的 TensorboardTimeSeries。

| JSON 表示法 |
|---|
| ``` { "tensorboardTimeSeries": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#TensorboardTimeSeries`) } ] } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardTimeSeries.batchCreate`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## CreateTensorboardTimeSeriesRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/create#google.cloud.aiplatform.v1beta1.TensorboardService.CreateTensorboardTimeSeries` 的請求訊息。
欄位 `parent` `string` 必填。要在其中建立 TensorboardTimeSeries 的 TensorboardRun 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}`
`tensorboardTimeSeriesId` `string` 選填。使用者指定的唯一 ID，用於 TensorboardTimeSeries，此 ID 會成為 TensorboardTimeSeries 資源名稱的最後一個組成部分。此值應符合 "\[a-z0-9\]\[a-z0-9-\]{0, 127}"
`tensorboardTimeSeries` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#TensorboardTimeSeries`)`` 必填。要建立的 TensorboardTimeSeries。

| JSON 表示法 |
|---|
| ``` { "parent": string, "tensorboardTimeSeriesId": string, "tensorboardTimeSeries": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#TensorboardTimeSeries`) } } ``` |