---
title: "方法：reasoningEngines.ws.v1.projects.locations.reasoningEngines.revisions.runtimeRevisions.api.bidiInvokeReasoningEngine"
original_title: "Method: reasoningEngines.ws.v1.projects.locations.reasoningEngines.revisions.runtimeRevisions.api.bidiInvokeReasoningEngine"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/reasoningEngines.ws.v1.projects.locations.reasoningEngines.revisions.runtimeRevisions.api/bidiInvokeReasoningEngine"
lastmod: "2026-11-07T05:27:57+00:00"
---

**完整名稱**：reasoningEngines.ws.v1.projects.locations.reasoningEngines.revisions.runtimeRevisions.api.bidiInvokeReasoningEngine

使用任意 WebSocket 請求呼叫推理引擎，以進行雙向串流

### 端點

post `https://{service-endpoint}/reasoningEngines/ws/v1/{name}/api/**`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 選填。 ReasoningEngine 的名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}` 或 `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/runtimeRevisions/{runtimeRevision}`

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HttpBody` 的執行個體。

### 回應主體

若成功，回應是通用 HTTP 回應，其格式由此方法定義。

### IAM 權限

在 `name` 資源上需要具備下列其中一項 [IAM](https://cloud.google.com/iam/docs) 權限，視資源類型而定：

- `aiplatform.reasoningEngines.query`
- `aiplatform.reasoningEngineRuntimeRevisions.query`

如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。