---
title: "方法：projects.locations.tensorboards.experiments.create"
original_title: "Method: projects.locations.tensorboards.experiments.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/create"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.create

建立 TensorboardExperiment。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/experiments`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 TensorboardExperiment 的 Tensorboard 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}`

### 查詢參數

`tensorboardExperimentId` `string` 必填。要用於 Tensorboard 實驗的 ID，此 ID 會成為 Tensorboard 實驗資源名稱的最後一個組成部分。

此值應為 1-128 個字元，有效字元為 `/[a-z][0-9]-/`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments#TensorboardExperiment` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments#TensorboardExperiment` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardExperiments.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。