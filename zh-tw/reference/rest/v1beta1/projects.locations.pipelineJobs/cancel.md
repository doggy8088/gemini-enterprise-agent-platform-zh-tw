---
title: "方法：projects.locations.pipelineJobs.cancel"
original_title: "Method: projects.locations.pipelineJobs.cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/cancel"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.pipelineJobs.cancel

取消 PipelineJob。對 PipelineJob 啟動非同步取消。伺服器會盡力取消管線，但不保證成功。用戶端可以使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/get#google.cloud.aiplatform.v1beta1.PipelineService.GetPipelineJob` 或其他方法，檢查取消是否成功，或管線是否在取消的情況下仍已完成。成功取消後，PipelineJob 不會被刪除，而是成為一個管線，其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.error` 值帶有 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status.FIELDS.code` 為 1，對應於 `code.CANCELLED`，且 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.state` 會設為 `CANCELLED`。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:cancel`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`name` `string` 必填。要取消的 PipelineJob 名稱。格式：`projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體是空的 JSON 物件。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.pipelineJobs.cancel`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
