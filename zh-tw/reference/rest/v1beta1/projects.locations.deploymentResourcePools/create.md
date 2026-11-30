---
title: "方法：projects.locations.deploymentResourcePools.create"
original_title: "Method: projects.locations.deploymentResourcePools.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/create"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.deploymentResourcePools.create

建立 DeploymentResourcePool。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/deploymentResourcePools`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。此 DeploymentResourcePool 將在其中建立的上層 Location 資源。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `deploymentResourcePool` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools#DeploymentResourcePool`)`` 必填。要建立的 DeploymentResourcePool。
`deploymentResourcePoolId` `string` 必填。要用於 DeploymentResourcePool 的 ID，此 ID 將成為 DeploymentResourcePool 資源名稱的最後一個組成部分。

長度上限為 63 個字元，有效字元為 `/^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$/`。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.deploymentResourcePools.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
