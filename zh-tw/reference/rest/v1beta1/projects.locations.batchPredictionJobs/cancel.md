---
title: "方法：projects.locations.batchPredictionJobs.cancel"
original_title: "Method: projects.locations.batchPredictionJobs.cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs/cancel"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.batchPredictionJobs.cancel

取消 BatchPredictionJob。

對 BatchPredictionJob 啟動非同步取消作業。伺服器會盡力取消工作，但不保證一定成功。用戶端可以使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs/get#google.cloud.aiplatform.v1beta1.JobService.GetBatchPredictionJob` 或其他方法，檢查取消是否成功，或工作是否雖然遭到取消卻仍已完成。取消成功時，BatchPredictionJob 不會遭到刪除；而是將其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.state` 設為 `CANCELLED`。工作已輸出的任何檔案都不會遭到刪除。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:cancel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要取消的 BatchPredictionJob 名稱。格式：`projects/{project}/locations/{location}/batchPredictionJobs/{batchPredictionJob}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空的 JSON 物件。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.batchPredictionJobs.cancel`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
