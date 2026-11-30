---
title: "方法：projects.locations.tensorboards.experiments.runs.timeSeries.get"
original_title: "Method: projects.locations.tensorboards.experiments.runs.timeSeries.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/get"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.runs.timeSeries.get

取得 TensorboardTimeSeries。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。TensorboardTimeSeries 資源的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{timeSeries}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#TensorboardTimeSeries` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardTimeSeries.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。