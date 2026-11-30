---
title: "方法：projects.locations.modelDeploymentMonitoringJobs.pause"
original_title: "Method: projects.locations.modelDeploymentMonitoringJobs.pause"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/pause"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.modelDeploymentMonitoringJobs.pause

暫停 ModelDeploymentMonitoringJob。若工作正在執行，伺服器會盡力取消該工作。會將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringJob.FIELDS.state` 標記為 'PAUSED'。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:pause`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要暫停的 ModelDeploymentMonitoringJob 的資源名稱。格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{modelDeploymentMonitoringJob}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空的 JSON 物件。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelDeploymentMonitoringJobs.pause`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
