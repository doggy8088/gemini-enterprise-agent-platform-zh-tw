---
title: "方法：projects.locations.indexEndpoints.undeployIndex"
original_title: "Method: projects.locations.indexEndpoints.undeployIndex"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/undeployIndex"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.indexEndpoints.undeployIndex

從 IndexEndpoint 取消部署 Index，從中移除 DeployedIndex，並釋放其使用的所有資源。

### 端點

post `https://{service-endpoint}/v1beta1/{indexEndpoint}:undeployIndex`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`indexEndpoint` `string` 必填。要從中取消部署 Index 的 IndexEndpoint 資源名稱。格式：`projects/{project}/locations/{location}/indexEndpoints/{indexEndpoint}`

### 請求主體

請求主體包含具有下列結構的資料：
欄位 `deployedIndexId` `string` 必填。要從 IndexEndpoint 取消部署的 DeployedIndex ID。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `indexEndpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.indexEndpoints.undeploy`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
