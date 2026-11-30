---
title: "方法：projects.locations.trainingPipelines.cancel"
original_title: "Method: projects.locations.trainingPipelines.cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/cancel"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.trainingPipelines.cancel

取消 TrainingPipeline。對 TrainingPipeline 啟動非同步取消。伺服器會盡力取消管線，但不保證成功。用戶端可以使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/get#google.cloud.aiplatform.v1beta1.PipelineService.GetTrainingPipeline` 或其他方法，檢查取消是否成功，或管線是否在取消後仍已完成。成功取消後，TrainingPipeline 不會被刪除；而是成為一個管線，其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.error` 值帶有 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status.FIELDS.code` 為 `1`，對應 `code.CANCELLED`，且 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.state` 會設為 `CANCELLED`。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:cancel`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints) 之一。

### 路徑參數

`name` `string` 必填。要取消的 TrainingPipeline 名稱。格式： `projects/{project}/locations/{location}/trainingPipelines/{trainingPipeline}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空的 JSON 物件。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.trainingPipelines.cancel`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。