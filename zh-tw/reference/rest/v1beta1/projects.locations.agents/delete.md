---
title: "方法：projects.locations.agents.delete"
original_title: "Method: projects.locations.agents.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/delete"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.agents.delete

刪除 Agent。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`name` `string` 必填。要刪除的 Agent 資源名稱。格式： `projects/{project}/locations/{location}/agents/{agent}`.

### 查詢參數

`force` `boolean` 選填。若為 true，屬於此 Agent 的任何 `Task` 都會隨之刪除。若為 false 或未設定，且此 Agent 仍至少有一個 `Task`，請求會失敗並傳回 `FAILED_PRECONDITION`，且不會刪除任何內容。

此欄位僅規範 `Task`，除此之外別無其他。Agent 擁有、但呼叫者從未指明的資源 -- 其 AI Application 與繫結至該應用程式的租戶專案、其 Workspace 身分、其服務擴充功能繫結 -- 會在每次刪除時隨 Agent 一併拆除，無論此欄位為何。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.agents.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
