---
title: "方法：projects.locations.semanticGovernancePolicies.patch"
original_title: "Method: projects.locations.semanticGovernancePolicies.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/patch"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.semanticGovernancePolicies.patch

更新 SemanticGovernancePolicy。

### 端點

patch `https://{service-endpoint}/v1beta1/{semanticGovernancePolicy.name}`   
`PATCH https://{service-endpoint}/v1beta1/{semanticGovernancePolicy.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`semanticGovernancePolicy.name` `string` 識別碼。SemanticGovernancePolicy 的資源名稱。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。`updateMask` 用於指定更新時要在 SemanticGovernancePolicy 資源中覆寫的欄位。`updateMask` 中指定的欄位是相對於資源，而非完整請求。欄位若在遮罩中，就會被覆寫。如果未提供遮罩，則請求訊息中已填入的所有欄位都會被覆寫。將 `updateMask` 設為 `*` 可覆寫所有欄位。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 要求主體

要求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies#SemanticGovernancePolicy` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `name` 資源：

- `aiplatform.semanticGovernancePolicies.update`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。