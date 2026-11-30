---
title: "方法：projects.locations.notebookRuntimes.assign"
original_title: "Method: projects.locations.notebookRuntimes.assign"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/assign"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.notebookRuntimes.assign

將 NotebookRuntime 指派給特定 Notebook 檔案的使用者。這個方法會傳回現有的指派，或產生新的指派。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/notebookRuntimes:assign`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要取得 NotebookRuntime 指派的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `notebookRuntimeTemplate` `string` 必填。NotebookRuntimeTemplate 的資源名稱，NotebookRuntime 會據此指派（重複使用或建立新的）。
`notebookRuntime` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes#NotebookRuntime`)`` 必填。提供用於 NotebookRuntime 指派的執行階段專屬資訊（例如執行階段擁有者、Notebook ID）。
`notebookRuntimeId` `string` 選填。使用者指定的 NotebookRuntime ID。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.notebookRuntimes.assign`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
