---
title: "方法：projects.locations.pipelineJobs.batchDelete"
original_title: "Method: projects.locations.pipelineJobs.batchDelete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/batchDelete"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.pipelineJobs.batchDelete

批次刪除 PipelineJob 作業是不可分割的。若失敗，則不會刪除任何 PipelineJob。若成功，則會刪除所有 PipelineJob。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/pipelineJobs:batchDelete`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`parent` `string` 必填。PipelineJob 父項資源的名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `names[]` `string` 必填。要刪除的 PipelineJob 名稱。一次批次最多可刪除 32 個 PipelineJob。格式：`projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}`

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.pipelineJobs.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
