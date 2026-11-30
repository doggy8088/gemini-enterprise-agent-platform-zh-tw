---
title: "方法：projects.locations.tensorboards.experiments.runs.batchCreate"
original_title: "Method: projects.locations.tensorboards.experiments.runs.batchCreate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/batchCreate"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.runs.batchCreate

批次建立 TensorboardRuns。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/runs:batchCreate`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要建立 TensorboardRuns 的 TensorboardExperiment 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` CreateTensorboardRunRequest 訊息中的 parent 欄位必須與此欄位相符。

### 請求主體

請求主體包含下列結構的資料：
欄位 `requests[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/batchCreate#CreateTensorboardRunRequest`)`` 必填。指定要建立的 TensorboardRuns 的請求訊息。一個批次最多可建立 1000 個 TensorboardRuns。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/batchCreate#google.cloud.aiplatform.v1beta1.TensorboardService.BatchCreateTensorboardRuns` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `tensorboardRuns[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs#TensorboardRun`)`` 已建立的 TensorboardRuns。

| JSON 表示法 |
|---|
| ``` { "tensorboardRuns": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs#TensorboardRun`) } ] } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardRuns.batchCreate`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## CreateTensorboardRunRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/create#google.cloud.aiplatform.v1beta1.TensorboardService.CreateTensorboardRun` 的請求訊息。
欄位 `parent` `string` 必填。要建立 TensorboardRun 的 TensorboardExperiment 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}`
`tensorboardRun` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs#TensorboardRun`)`` 必填。要建立的 TensorboardRun。
`tensorboardRunId` `string` 必填。要用於 Tensorboard 執行的 ID，此 ID 會成為 Tensorboard 執行資源名稱的最後一個組成部分。

此值應為 1-128 個字元，有效字元為 `/[a-z][0-9]-/`。

| JSON 表示法 |
|---|
| ``` { "parent": string, "tensorboardRun": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs#TensorboardRun`) }, "tensorboardRunId": string } ``` |