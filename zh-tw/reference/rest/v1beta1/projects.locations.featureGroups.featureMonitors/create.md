---
title: "方法：projects.locations.featureGroups.featureMonitors.create"
original_title: "Method: projects.locations.featureGroups.featureMonitors.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/create"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.featureGroups.featureMonitors.create

在指定的專案、位置與 FeatureGroup 中建立新的 FeatureMonitor。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/featureMonitors`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 FeatureMonitor 的 FeatureGroup 資源名稱。格式：`projects/{project}/locations/{location}/featureGroups/{featuregroup}`

### 查詢參數

`featureMonitorId` `string` 必填。要用於此 FeatureMonitor 的 ID，此 ID 將成為 FeatureGroup 資源名稱的最後一個組成部分。

此值最多可為 60 個字元，有效字元為 `[a-z0-9_]`。第一個字元不能是數字。

此值在 FeatureGroup 內必須是唯一的。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors#FeatureMonitor` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureMonitors.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
