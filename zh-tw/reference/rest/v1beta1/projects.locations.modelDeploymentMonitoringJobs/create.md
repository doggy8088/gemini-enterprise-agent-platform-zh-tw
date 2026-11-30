---
title: "方法：projects.locations.modelDeploymentMonitoringJobs.create"
original_title: "Method: projects.locations.modelDeploymentMonitoringJobs.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/create"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.modelDeploymentMonitoringJobs.create

建立 ModelDeploymentMonitoringJob。此工作會依設定的間隔定期執行。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/modelDeploymentMonitoringJobs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。ModelDeploymentMonitoringJob 的上層。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringJob` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringJob` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelDeploymentMonitoringJobs.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
