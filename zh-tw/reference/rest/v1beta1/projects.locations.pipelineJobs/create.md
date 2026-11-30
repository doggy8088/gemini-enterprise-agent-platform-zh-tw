---
title: "方法：projects.locations.pipelineJobs.create"
original_title: "Method: projects.locations.pipelineJobs.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/create"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.pipelineJobs.create

建立 PipelineJob。建立的 PipelineJob 會立即執行。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/pipelineJobs`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`parent` `string` 必填。要在其中建立 PipelineJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`pipelineJobId` `string` 要用於 PipelineJob 的 ID，將成為 PipelineJob 名稱的最後一個組成部分。若未提供，將自動產生 ID。

此值長度應小於 128 個字元，有效字元為 `/[a-z][0-9]-/`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob` 執行個體。

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.pipelineJobs.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
