---
title: "方法：projects.locations.publishers.models.predictLongRunning"
original_title: "Method: projects.locations.publishers.models.predictLongRunning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/predictLongRunning"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.publishers.models.predictLongRunning

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:predictLongRunning`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` 或 `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `instances[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 必填。作為預測呼叫輸入的執行個體。DeployedModel 對每次請求支援的執行個體數量可能設有上限；超出上限時，若為 AutoML 模型，預測呼叫會發生錯誤；若為客戶建立的模型，其行為依該模型的說明文件而定。任一執行個體的結構描述可透過 Endpoint 的 DeployedModels 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.model` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.predict_schemata` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.instance_schema_uri` 指定。
`parameters` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。控管預測的參數。參數的結構描述可透過 Endpoint 的 DeployedModels 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.model` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.predict_schemata` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.parameters_schema_uri` 指定。
`labels` `map (key: string, value: string)` 選填。具有使用者定義中繼資料的請求標籤。僅用於計費與報表。

標籤鍵與標籤值不得超過 63 個字元（Unicode 碼位），且只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。標籤值為選填。標籤鍵必須以字母開頭。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).