---
title: "方法：projects.locations.featurestores.entityTypes.delete"
original_title: "Method: projects.locations.featurestores.entityTypes.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/delete"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.delete

刪除單一 EntityType。EntityType 不得包含任何 Feature，否則必須將 `force` 設為 true，請求才會成功。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 EntityType 名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`

### 查詢參數

`force` `boolean` 若設為 true，也會刪除此 EntityType 的所有 Feature。（否則，只有在 EntityType 沒有 Feature 時，請求才會成功。）

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.entityTypes.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
