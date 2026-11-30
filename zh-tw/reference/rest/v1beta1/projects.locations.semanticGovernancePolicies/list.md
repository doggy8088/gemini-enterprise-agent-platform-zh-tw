---
title: "方法：projects.locations.semanticGovernancePolicies.list"
original_title: "Method: projects.locations.semanticGovernancePolicies.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.semanticGovernancePolicies.list

列出指定位置中的 SemanticGovernancePolicy。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/semanticGovernancePolicies`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 SemanticGovernancePolicy 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`pageSize` `integer` 選填。清單頁面大小。若為零，則使用預設頁面大小 10。
`pageToken` `string` 選填。標準清單頁面 token。

### 要求主體

要求主體必須為空白。

### 回應主體

SemanticGovernancePolicyService.ListSemanticGovernancePolicies 的回應訊息。

若成功，回應主體包含以下結構的資料：
欄位 `semanticGovernancePolicies[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies#SemanticGovernancePolicy`)`` SemanticGovernancePolicies 的清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "semanticGovernancePolicies": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies#SemanticGovernancePolicy`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `parent` 資源：

- `aiplatform.semanticGovernancePolicies.list`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
