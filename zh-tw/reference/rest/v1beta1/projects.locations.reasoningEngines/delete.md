---
title: "方法：projects.locations.reasoningEngines.delete"
original_title: "Method: projects.locations.reasoningEngines.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/delete"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.delete

刪除推理引擎。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 ReasoningEngine 資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 查詢參數

`force` `boolean` 選填。若設為 true，這個推理引擎的子資源也會一併刪除。否則，當推理引擎尚有未刪除的子資源時，請求會失敗並傳回 FAILED_PRECONDITION 錯誤。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `name` 資源：

- `aiplatform.reasoningEngines.delete`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
