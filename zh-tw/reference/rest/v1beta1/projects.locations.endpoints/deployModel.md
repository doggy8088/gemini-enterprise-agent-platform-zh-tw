---
title: "方法：projects.locations.endpoints.deployModel"
original_title: "Method: projects.locations.endpoints.deployModel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/deployModel"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.endpoints.deployModel

將 Model 部署至此 Endpoint，並在其中建立 DeployedModel。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:deployModel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。要在其中部署 Model 的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `deployedModel` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel`)`` 必填。要在 Endpoint 內建立的 DeployedModel。請注意，必須更新 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.traffic_split`，DeployedModel 才會開始接收流量，更新方式可以是隨此呼叫一併進行，或透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/patch#google.cloud.aiplatform.v1beta1.EndpointService.UpdateEndpoint`。
`trafficSplit` `map (key: string, value: integer)` 將 DeployedModel 的 ID 對應至應轉送至該 DeployedModel 的 Endpoint 流量百分比。

若此欄位為非空值，則 Endpoint 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.traffic_split` 將會被覆寫為此值。若要參照剛部署的 Model 的 ID，應使用 "0"，此方法會以新的 DeployedModel 的實際 ID 填入該處。流量百分比值加總必須為 100。

若此欄位為空值，則 Endpoint 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.traffic_split` 不會更新。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.deploy`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).