---
title: "方法：projects.locations.updateSemanticGovernancePolicyEngine"
original_title: "Method: projects.locations.updateSemanticGovernancePolicyEngine"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/updateSemanticGovernancePolicyEngine"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.updateSemanticGovernancePolicyEngine

更新 SemanticGovernancePolicyEngine。

此方法會執行 upsert 作業。如果 SemanticGovernancePolicyEngine 資源不存在，系統會建立該資源。否則，系統會更新該資源。

### 端點

patch `https://{service-endpoint}/v1beta1/{semanticGovernancePolicyEngine.name}`   
`PATCH https://{service-endpoint}/v1beta1/{semanticGovernancePolicyEngine.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`semanticGovernancePolicyEngine.name` `string` 識別碼。SemanticGovernancePolicyEngine 的資源名稱。格式：projects/{project}/locations/{location}/semanticGovernancePolicyEngine

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指定更新時要在 SemanticGovernancePolicyEngine 資源中覆寫的欄位。updateMask 中指定的欄位是相對於資源本身而言。如果未提供 updateMask，系統會覆寫所有欄位。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SemanticGovernancePolicyEngine` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.semanticGovernancePolicyEngine.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。