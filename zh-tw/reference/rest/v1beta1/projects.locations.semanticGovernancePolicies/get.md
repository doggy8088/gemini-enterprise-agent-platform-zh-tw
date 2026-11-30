---
title: "方法：projects.locations.semanticGovernancePolicies.get"
original_title: "Method: projects.locations.semanticGovernancePolicies.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/get"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.semanticGovernancePolicies.get

取得 SemanticGovernancePolicy。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。SemanticGovernancePolicy 資源的名稱。格式：`projects/{project}/locations/{location}/semanticGovernancePolicies/{semanticGovernancePolicy}`

### 要求主體

要求主體必須為空白。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies#SemanticGovernancePolicy` 的執行個體。

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `name` 資源：

- `aiplatform.semanticGovernancePolicies.get`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
