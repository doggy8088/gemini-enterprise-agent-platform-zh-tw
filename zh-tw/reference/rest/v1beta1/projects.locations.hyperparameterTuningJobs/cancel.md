---
title: "方法：projects.locations.hyperparameterTuningJobs.cancel"
original_title: "Method: projects.locations.hyperparameterTuningJobs.cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.hyperparameterTuningJobs/cancel"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.hyperparameterTuningJobs.cancel

取消超參數調校作業。對超參數調校作業啟動非同步取消。伺服器會盡力取消作業，但不保證成功。用戶端可以使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.hyperparameterTuningJobs/get#google.cloud.aiplatform.v1beta1.JobService.GetHyperparameterTuningJob` 或其他方法，檢查取消是否成功，或作業是否在取消的情況下仍已完成。成功取消後，超參數調校作業不會被刪除，而是成為一個作業，其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.hyperparameterTuningJobs#HyperparameterTuningJob.FIELDS.error` 值帶有 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status.FIELDS.code` 為 1，對應於 `code.CANCELLED`，且 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.hyperparameterTuningJobs#HyperparameterTuningJob.FIELDS.state` 會設為 `CANCELLED`。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:cancel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要取消的超參數調校作業名稱。格式：`projects/{project}/locations/{location}/hyperparameterTuningJobs/{hyperparameterTuningJob}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體是空的 JSON 物件。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.hyperparameterTuningJobs.cancel`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
