---
title: "方法：projects.locations.updateRagEngineConfig"
original_title: "Method: projects.locations.updateRagEngineConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/updateRagEngineConfig"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.updateRagEngineConfig

更新 RagEngineConfig。

### 端點

patch `https://{service-endpoint}/v1beta1/{ragEngineConfig.name}`   
`PATCH https://{service-endpoint}/v1beta1/{ragEngineConfig.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`ragEngineConfig.name` `string` 識別碼。RagEngineConfig 的名稱。格式：`projects/{project}/locations/{location}/ragEngineConfig`

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragEngineConfigs.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。