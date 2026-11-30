---
title: "方法：projects.locations.tensorboards.experiments.runs.patch"
original_title: "Method: projects.locations.tensorboards.experiments.runs.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/patch"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.runs.patch

更新 TensorboardRun。

### 端點

patch `https://{service-endpoint}/v1beta1/{tensorboardRun.name}`   
`PATCH https://{service-endpoint}/v1beta1/{tensorboardRun.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`tensorboardRun.name` `string` 僅供輸出。TensorboardRun 的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}`

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。欄位遮罩用於指定要在更新時覆寫的 TensorboardRun 資源欄位。updateMask 中指定的欄位是相對於資源，而非完整請求。若欄位位於遮罩中，就會被覆寫。若使用者未提供遮罩，則在指定新值時會覆寫所有欄位。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs#TensorboardRun` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs#TensorboardRun` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardRuns.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。