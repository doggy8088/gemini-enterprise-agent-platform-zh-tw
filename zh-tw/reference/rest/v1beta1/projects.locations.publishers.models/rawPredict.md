---
title: "方法：projects.locations.publishers.models.rawPredict"
original_title: "Method: projects.locations.publishers.models.rawPredict"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/rawPredict"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.publishers.models.rawPredict

使用任意 HTTP 承載執行線上預測。

回應包含下列 HTTP 標頭：

- `X-Vertex-AI-Endpoint-id`：提供此次預測服務的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint` 的 ID。

- `X-Vertex-AI-Deployed-Model-id`：提供此次預測服務的 Endpoint 之 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel` 的 ID。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:rawPredict`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `httpBody` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HttpBody`)`` 預測輸入。支援 HTTP 標頭與任意資料承載。

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel` 對每次請求支援的執行個體數量可能設有上限。當 AutoML 模型超出此限制時，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/rawPredict#google.cloud.aiplatform.v1beta1.PredictionService.RawPredict` 方法會傳回錯誤。當自訂訓練的模型超出此限制時，行為會因模型而異。

建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model` 時，可以在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.instance_schema_uri` 欄位中指定每個執行個體的結構描述。當您將 `Model` 以 `DeployedModel` 的形式部署至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint` 並使用 `models.rawPredict` 方法時，即適用此結構描述。

### 回應主體

若成功，回應為一般 HTTP 回應，其格式由該方法定義。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).