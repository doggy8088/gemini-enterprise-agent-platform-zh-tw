---
title: "方法：projects.locations.notebookExecutionJobs.get"
original_title: "Method: projects.locations.notebookExecutionJobs.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs/get"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.notebookExecutionJobs.get

取得 NotebookExecutionJob。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`name` `string` 必填。NotebookExecutionJob 資源的名稱。

### 查詢參數

`view` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NotebookExecutionJobView`)`` 選填。NotebookExecutionJob 檢視。預設為 BASIC。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs#NotebookExecutionJob` 的執行個體。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.notebookExecutionJobs.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。