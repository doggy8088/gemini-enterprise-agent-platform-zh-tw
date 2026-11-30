---
title: "方法：projects.locations.modelDeploymentMonitoringJobs.resume"
original_title: "Method: projects.locations.modelDeploymentMonitoringJobs.resume"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/resume"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.modelDeploymentMonitoringJobs.resume

恢復已暫停的 ModelDeploymentMonitoringJob。將從下一個排定的時間開始執行。已刪除的 ModelDeploymentMonitoringJob 無法恢復。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:resume`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要恢復的 ModelDeploymentMonitoringJob 的資源名稱。格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{modelDeploymentMonitoringJob}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空的 JSON 物件。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelDeploymentMonitoringJobs.resume`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
