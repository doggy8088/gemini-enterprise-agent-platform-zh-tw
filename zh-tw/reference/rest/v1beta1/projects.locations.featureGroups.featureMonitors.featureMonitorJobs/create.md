---
title: "方法：projects.locations.featureGroups.featureMonitors.featureMonitorJobs.create"
original_title: "Method: projects.locations.featureGroups.featureMonitors.featureMonitorJobs.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/create"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featureGroups.featureMonitors.featureMonitorJobs.create

建立新的特徵監控作業。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/featureMonitorJobs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要建立 FeatureMonitorJob 的 FeatureMonitor 資源名稱。格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}/featureMonitors/{featureMonitor}`

### 查詢參數

`featureMonitorJobId` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。僅供輸出。特徵監控作業的系統產生 ID。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs#FeatureMonitorJob` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs#FeatureMonitorJob` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureMonitorJobs.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
