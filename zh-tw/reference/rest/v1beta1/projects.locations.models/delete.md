---
title: "方法：projects.locations.models/delete"
original_title: "Method: projects.locations.models/delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/delete"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.models.delete

刪除 Model。

若任何 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint` 資源在其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.deployed_models` 欄位中含有以該模型為基礎的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel`，則無法刪除該模型。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 Model 資源名稱。格式：`projects/{project}/locations/{location}/models/{model}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
