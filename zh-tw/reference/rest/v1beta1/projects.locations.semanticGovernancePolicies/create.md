---
title: "方法：projects.locations.semanticGovernancePolicies.create"
original_title: "Method: projects.locations.semanticGovernancePolicies.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/create"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.semanticGovernancePolicies.create

建立 SemanticGovernancePolicy。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/semanticGovernancePolicies`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要建立 SemanticGovernancePolicy 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`semanticGovernancePolicyId` `string` 必填。要用於 SemanticGovernancePolicy 的 ID，該 ID 將成為 SemanticGovernancePolicy 資源名稱的最後一個組成部分。

此值最多可為 63 個字元，有效字元為 `[a-z0-9-]`。第一個字元不得為數字或連字號。最後一個字元必須是字母或數字。

### 要求主體

要求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies#SemanticGovernancePolicy` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `parent` 資源：

- `aiplatform.semanticGovernancePolicies.create`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
