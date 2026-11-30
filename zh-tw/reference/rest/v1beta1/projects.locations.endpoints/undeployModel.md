---
title: "方法：projects.locations.endpoints.undeployModel"
original_title: "Method: projects.locations.endpoints.undeployModel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/undeployModel"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.endpoints.undeployModel

從 Endpoint 取消部署 Model，從中移除 DeployedModel，並釋放其正在使用的所有資源。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:undeployModel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。要從中取消部署 Model 的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `deployedModelId` `string` 必填。要從 Endpoint 取消部署的 DeployedModel ID。
`trafficSplit` `map (key: string, value: integer)` 若提供此欄位，Endpoint 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.traffic_split` 將會以此欄位的值覆寫。若正在從 Endpoint 取消部署最後一個 DeployedModel，此呼叫傳回時 \[Endpoint.traffic_split\] 一定會是空的。只有在方法執行時，DeployedModel 未獲指派任何流量，或此欄位取消指派其所有流量時，才能成功取消部署 DeployedModel。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.undeploy`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).