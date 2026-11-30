---
title: "方法：projects.locations.notebookRuntimes.upgrade"
original_title: "Method: projects.locations.notebookRuntimes.upgrade"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/upgrade"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.notebookRuntimes.upgrade

升級 NotebookRuntime。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:upgrade`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints) 之一。

### 路徑參數

`name` `string` 必填。欲升級的 NotebookRuntime 資源名稱。不檢查名稱是否符合有效的 NotebookRuntime 資源名稱格式；若 Spanner 中沒有此 NotebookRuntime，直接擲出 NotFound 例外。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.notebookRuntimes.upgrade`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
