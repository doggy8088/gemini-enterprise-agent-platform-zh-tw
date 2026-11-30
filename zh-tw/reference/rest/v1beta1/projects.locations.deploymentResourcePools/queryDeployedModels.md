---
title: "方法：projects.locations.deploymentResourcePools.queryDeployedModels"
original_title: "Method: projects.locations.deploymentResourcePools.queryDeployedModels"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/queryDeployedModels"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.deploymentResourcePools.queryDeployedModels

列出已部署在這個 DeploymentResourcePool 上的 DeployedModels。

### 端點

get `https://{service-endpoint}/v1beta1/{deploymentResourcePool}:queryDeployedModels`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`deploymentResourcePool` `string` 必填。要查詢的目標 DeploymentResourcePool 名稱。格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deploymentResourcePool}`

### 查詢參數

`pageSize` `integer` 要傳回的 DeployedModels 數量上限。服務傳回的數量可能會少於此值。
`pageToken` `string` 從前一次 `deploymentResourcePools.queryDeployedModels` 呼叫收到的頁面 token。請提供此 token 以擷取下一頁。

進行分頁時，提供給 `deploymentResourcePools.queryDeployedModels` 的所有其他參數，都必須與提供頁面 token 的呼叫相符。

### 請求主體

請求主體必須為空。

### 回應主體

deploymentResourcePools.queryDeployedModels 方法的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `deployedModels[]
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel`)``

> [!WARNING]
> This item is deprecated!

已淘汰。請改用 deployedModelRefs。
`nextPageToken` `string` 可做為 `pageToken` 傳送以擷取下一頁的 token。若省略此欄位，表示沒有後續頁面。
`deployedModelRefs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.DeployedModelRef`)`` 共用指定 deploymentResourcePool 的 DeployedModels 參照。
`totalDeployedModelCount` `integer` 此 DeploymentResourcePool 上的 DeployedModels 總數。
`totalEndpointCount` `integer` 在此 DeploymentResourcePool 上擁有 DeployedModels 的端點總數。

| JSON 表示法 |
|---|
| ``` { "deployedModels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel`) } ], "nextPageToken": string, "deployedModelRefs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.DeployedModelRef`) } ], "totalDeployedModelCount": integer, "totalEndpointCount": integer } ``` |

### IAM 權限

在 `deploymentResourcePool` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.deploymentResourcePools.queryDeployedModels`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
