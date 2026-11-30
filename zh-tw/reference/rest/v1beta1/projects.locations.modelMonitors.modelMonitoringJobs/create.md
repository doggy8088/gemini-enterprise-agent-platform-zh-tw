---
title: "方法：projects.locations.modelMonitors.modelMonitoringJobs.create"
original_title: "Method: projects.locations.modelMonitors.modelMonitoringJobs.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs/create"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.modelMonitors.modelMonitoringJobs.create

建立 ModelMonitoringJob。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/modelMonitoringJobs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。ModelMonitoringJob 的父項。格式：`projects/{project}/locations/{location}/modelMoniitors/{modelMonitor}`

### 查詢參數

`modelMonitoringJobId` `string` 要用於模型監控作業的 ID，該 ID 將成為模型監控作業資源名稱的最後一個元件。

長度上限為 63 個字元，有效字元為 `/^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$/`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelMonitoringJobs.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
