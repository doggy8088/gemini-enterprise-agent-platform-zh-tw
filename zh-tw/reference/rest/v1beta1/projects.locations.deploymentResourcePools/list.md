---
title: "方法：projects.locations.deploymentResourcePools.list"
original_title: "Method: projects.locations.deploymentResourcePools.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/list"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.deploymentResourcePools.list

列出 Location 中的 DeploymentResourcePools。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/deploymentResourcePools`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。擁有此 DeploymentResourcePools 集合的上層 Location。格式：`projects/{project}/locations/{location}`

### 查詢參數

`pageSize` `integer` 要傳回的 DeploymentResourcePools 數量上限。服務傳回的數量可能會少於此值。
`pageToken` `string` 從前一次 `deploymentResourcePools.list` 呼叫收到的頁面 token。請提供此 token 以擷取下一頁。

進行分頁時，提供給 `deploymentResourcePools.list` 的所有其他參數，都必須與提供頁面 token 的呼叫相符。

### 請求主體

請求主體必須為空。

### 回應主體

deploymentResourcePools.list 方法的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `deploymentResourcePools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools#DeploymentResourcePool`)`` 指定 Location 的 DeploymentResourcePools。
`nextPageToken` `string` 可做為 `pageToken` 傳送以擷取下一頁的 token。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "deploymentResourcePools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools#DeploymentResourcePool`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.deploymentResourcePools.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
