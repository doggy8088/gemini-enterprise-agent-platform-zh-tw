---
title: "方法：projects.locations.indexes.delete"
original_title: "Method: projects.locations.indexes.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/delete"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.indexes.delete

刪除 Index。只有當 Index 的所有 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#Index.FIELDS.deployed_indexes` 都已取消部署時，才能刪除該 Index。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 Index 資源名稱。格式：`projects/{project}/locations/{location}/indexes/{index}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要對 `name` 資源具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.indexes.delete`

如需詳細資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
