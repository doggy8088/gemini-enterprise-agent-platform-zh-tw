---
title: "方法：reasoningEngines.v1beta1.projects.locations.reasoningEngines.runtimeRevisions.api.invokeReasoningEngine"
original_title: "Method: reasoningEngines.v1beta1.projects.locations.reasoningEngines.runtimeRevisions.api.invokeReasoningEngine"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/reasoningEngines.v1beta1.projects.locations.reasoningEngines.runtimeRevisions.api/invokeReasoningEngine"
lastmod: "2026-11-07T05:27:57+00:00"
---

**完整名稱**：reasoningEngines.v1beta1.projects.locations.reasoningEngines.runtimeRevisions.api.invokeReasoningEngine

使用任意 HTTP 請求呼叫推理引擎，適用於一元與伺服器端串流兩種情況。

### 端點

patch `https://{service-endpoint}/reasoningEngines/v1beta1/{name}/api/**`   
`PATCH https://{service-endpoint}/reasoningEngines/v1beta1/{name}/api/**`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要使用的 ReasoningEngine 資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}` 或 `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/runtimeRevisions/{runtimeRevision}`

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HttpBody` 的執行個體。

### 回應主體

若成功，回應是通用 HTTP 回應，其格式由方法定義。

### IAM 權限

需要下列其中一項 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `name` 資源，視資源類型而定：

- `aiplatform.reasoningEngines.query`
- `aiplatform.reasoningEngineRuntimeRevisions.query`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
