---
title: "方法：projects.locations.getSemanticGovernancePolicyEngine"
original_title: "Method: projects.locations.getSemanticGovernancePolicyEngine"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/getSemanticGovernancePolicyEngine"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.getSemanticGovernancePolicyEngine

取得 SemanticGovernancePolicyEngine。

SemanticGovernancePolicyEngine 是單一執行個體資源，會在其父項建立時建立，並在其父項刪除時刪除。此方法會擷取語意治理政策引擎的目前狀態。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要擷取的 SemanticGovernancePolicyEngine 資源名稱。格式：projects/{project}/locations/{location}/semanticGovernancePolicyEngine

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SemanticGovernancePolicyEngine` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.semanticGovernancePolicyEngine.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。