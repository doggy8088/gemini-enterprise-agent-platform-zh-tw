---
title: "方法：projects.locations.semanticGovernancePolicies.delete"
original_title: "Method: projects.locations.semanticGovernancePolicies.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/delete"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.semanticGovernancePolicies.delete

刪除 SemanticGovernancePolicy。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 SemanticGovernancePolicy 資源名稱。格式：`projects/{project}/locations/{location}/semanticGovernancePolicies/{semanticGovernancePolicy}`

### 查詢參數

`etag` `string` 選填。SemanticGovernancePolicy 的 etag。若有提供 etag，且與 SemanticGovernancePolicy 目前的 etag 不符，刪除作業將遭到封鎖，並傳回 ABORTED 錯誤。

### 要求主體

要求主體必須為空白。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `name` 資源：

- `aiplatform.semanticGovernancePolicies.delete`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
