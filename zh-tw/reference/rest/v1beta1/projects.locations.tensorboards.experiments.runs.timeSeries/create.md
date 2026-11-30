---
title: "方法：projects.locations.tensorboards.experiments.runs.timeSeries.create"
original_title: "Method: projects.locations.tensorboards.experiments.runs.timeSeries.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/create"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.runs.timeSeries.create

建立 TensorboardTimeSeries。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/timeSeries`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 TensorboardTimeSeries 的 TensorboardRun 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}`

### 查詢參數

`tensorboardTimeSeriesId` `string` 選填。使用者指定的唯一 ID，用於 TensorboardTimeSeries，會成為 TensorboardTimeSeries 資源名稱的最後一個元件。此值應符合 "\[a-z0-9\]\[a-z0-9-\]{0, 127}"

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#TensorboardTimeSeries` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#TensorboardTimeSeries` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardTimeSeries.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。