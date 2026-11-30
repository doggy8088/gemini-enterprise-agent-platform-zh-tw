---
title: "方法：projects.locations.reasoningEngines.getIamPolicy"
original_title: "Method: projects.locations.reasoningEngines.getIamPolicy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/getIamPolicy"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.getIamPolicy

取得資源的存取控制政策。若資源存在且未設定政策，會傳回空白政策。

### 端點

post `https://{service-endpoint}/v1beta1/{resource}:getIamPolicy`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`resource` `string` 必填：要請求其政策的資源。請參閱 [Resource names](https://cloud.google.com/apis/design/resource_names)，瞭解此欄位的適當值。

### 查詢參數

`options` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GetIamPolicyRequest#GetPolicyOptions`)`` 選填：用於指定 `reasoningEngines.getIamPolicy` 選項的 `GetPolicyOptions` 物件。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Policy` 的執行個體。

### IAM 權限

需要下列其中一項 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `resource` 資源，視資源類型而定：

- `aiplatform.agents.getIamPolicy`
- `aiplatform.endpoints.getIamPolicy`
- `aiplatform.entityTypes.getIamPolicy`
- `aiplatform.featureGroups.getIamPolicy`
- `aiplatform.featureOnlineStores.getIamPolicy`
- `aiplatform.featureViews.getIamPolicy`
- `aiplatform.featurestores.getIamPolicy`
- `aiplatform.notebookRuntimeTemplates.getIamPolicy`
- `aiplatform.reasoningEngines.getIamPolicy`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
