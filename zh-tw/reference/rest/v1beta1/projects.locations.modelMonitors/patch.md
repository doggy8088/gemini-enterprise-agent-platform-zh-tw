---
title: "方法：projects.locations.modelMonitors.patch"
original_title: "Method: projects.locations.modelMonitors.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/patch"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.modelMonitors.patch

更新 ModelMonitor。

### 端點

patch `https://{service-endpoint}/v1beta1/{modelMonitor.name}`   
`PATCH https://{service-endpoint}/v1beta1/{modelMonitor.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`modelMonitor.name` `string` 不可變更。ModelMonitor 的資源名稱。格式：`projects/{project}/locations/{location}/modelMonitors/{modelMonitor}`.

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。指定要更新哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#ModelMonitor` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelMonitors.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
