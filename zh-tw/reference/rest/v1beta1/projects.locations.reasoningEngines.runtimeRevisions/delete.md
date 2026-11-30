---
title: "方法：projects.locations.reasoningEngines.runtimeRevisions.delete"
original_title: "Method: projects.locations.reasoningEngines.runtimeRevisions.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/delete"
lastmod: "2026-11-07T05:27:57+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.runtimeRevisions.delete

刪除推理引擎修訂版本。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`name` `string` 必填。要刪除的 ReasoningEngineRuntimeRevision 資源的名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/runtimeRevisions/{runtimeRevision}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.reasoningEngineRuntimeRevisions.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。