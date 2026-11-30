---
title: "方法：projects.locations.modelDeploymentMonitoringJobs.patch"
original_title: "Method: projects.locations.modelDeploymentMonitoringJobs.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/patch"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.modelDeploymentMonitoringJobs.patch

更新 ModelDeploymentMonitoringJob。

### 端點

patch `https://{service-endpoint}/v1beta1/{modelDeploymentMonitoringJob.name}`   
`PATCH https://{service-endpoint}/v1beta1/{modelDeploymentMonitoringJob.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`modelDeploymentMonitoringJob.name` `string` 僅供輸出。ModelDeploymentMonitoringJob 的資源名稱。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩用於指定要在更新時覆寫 ModelDeploymentMonitoringJob 資源中的哪些欄位。updateMask 中指定的欄位是相對於資源，而非完整請求。若某個欄位位於遮罩中，就會被覆寫。若使用者未提供遮罩，則只會覆寫請求中出現的非空欄位。將 updateMask 設為 `*` 可覆寫所有欄位。對於目標設定，使用者可以提供 modelDeploymentMonitoringObjectiveConfigs 的更新遮罩，或其巢狀欄位的任意組合，例如：modelDeploymentMonitoringObjectiveConfigs.objective_config.training_dataset。

可更新的欄位：

- `displayName`
- `modelDeploymentMonitoringScheduleConfig`
- `modelMonitoringAlertConfig`
- `loggingSamplingStrategy`
- `labels`
- `logTtl`
- `enableMonitoringPipelineLogs` . and
- `modelDeploymentMonitoringObjectiveConfigs` . or
- `modelDeploymentMonitoringObjectiveConfigs.objective_config.training_dataset`
- `modelDeploymentMonitoringObjectiveConfigs.objective_config.training_prediction_skew_detection_config`
- `modelDeploymentMonitoringObjectiveConfigs.objective_config.prediction_drift_detection_config`

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringJob` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelDeploymentMonitoringJobs.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
