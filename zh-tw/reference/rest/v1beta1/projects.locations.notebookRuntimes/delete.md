---
title: "方法：projects.locations.notebookRuntimes.delete"
original_title: "Method: projects.locations.notebookRuntimes.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/delete"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.notebookRuntimes.delete

刪除 NotebookRuntime。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 NotebookRuntime 資源名稱。若 Spanner 中沒有這樣的 NotebookRuntime，請直接擲出 NotFound 例外，而不要檢查名稱是否為有效的 NotebookRuntime 資源名稱格式。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.notebookRuntimes.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
