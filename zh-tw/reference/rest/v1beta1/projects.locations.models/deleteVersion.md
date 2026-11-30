---
title: "方法：projects.locations.models/deleteVersion"
original_title: "Method: projects.locations.models/deleteVersion"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/deleteVersion"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.models.deleteVersion

刪除 Model 版本。

只有在沒有任何 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel` 是由此版本建立的情況下，才能刪除 Model 版本。不允許刪除 Model 中唯一的版本。請改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/delete#google.cloud.aiplatform.v1beta1.ModelService.DeleteModel` 刪除 Model。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}:deleteVersion`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的模型版本名稱，其中須明確包含版本 ID。

範例：`projects/{project}/locations/{location}/models/{model}@1234`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
