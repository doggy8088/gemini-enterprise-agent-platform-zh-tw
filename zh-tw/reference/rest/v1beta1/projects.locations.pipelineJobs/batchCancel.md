---
title: "方法：projects.locations.pipelineJobs.batchCancel"
original_title: "Method: projects.locations.pipelineJobs.batchCancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/batchCancel"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.pipelineJobs.batchCancel

批次取消 PipelineJob。首先，伺服器會檢查所有作業是否皆處於非終端狀態，並略過已終止的作業。若作業失敗，則不會取消任何管線作業。伺服器會定期輪詢所有管線作業的狀態，以檢查取消狀態。此作業會傳回 LRO。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/pipelineJobs:batchCancel`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`parent` `string` 必填。PipelineJob 父項資源的名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `names[]` `string` 必填。要取消的 PipelineJob 名稱。一次批次最多可取消 32 個 PipelineJob。格式：`projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}`

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.pipelineJobs.cancel`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
