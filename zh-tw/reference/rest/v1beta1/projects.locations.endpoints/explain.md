---
title: "方法：projects.locations.endpoints.explain"
original_title: "Method: projects.locations.endpoints.explain"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.endpoints.explain

執行線上解說。

若指定了 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#body.request_body.FIELDS.deployed_model_id`，則對應的 endpoints.deployModel 必須已填入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.explanation_spec`。若未指定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#body.request_body.FIELDS.deployed_model_id`，則所有 DeployedModel 都必須已填入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.explanation_spec`。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:explain`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。要求提供解說服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `instances[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 必填。作為解說呼叫輸入的執行個體。DeployedModel 可能會限制每次請求可支援的執行個體數量上限；超出上限時，若為 AutoML 模型，解說呼叫會發生錯誤，若為客戶建立的模型，則依該模型的說明文件所述行為處理。任何單一執行個體的結構，可透過 Endpoint 的 DeployedModel 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.model` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.predict_schemata` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.instance_schema_uri` 指定。
`parameters` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 控管預測的參數。參數的結構可透過 Endpoint 的 DeployedModel 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.model` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.predict_schemata` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.parameters_schema_uri` 指定。
`explanationSpecOverride` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#ExplanationSpecOverride`)`` 若有指定，會覆寫 DeployedModel 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.explanation_spec`。可用於以不同設定解說預測結果，例如：- 解說前 5 名預測結果，而非前 1 名；- 增加歸因方法的路徑數或步驟數，以減少近似誤差；- 使用不同的基準來解說預測結果。
`concurrentExplanationSpecOverride` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#ExplanationSpecOverride`))`` 選填。此欄位與上述欄位相同，但支援多個解說平行進行。鍵可以是任何字串。每個覆寫都會針對模型執行，之後其解說會分組在一起。

注意：這些解說會在已部署模型中的預設解說之外**另外**執行。
`deployedModelId` `string` 若有指定，這個 ExplainRequest 將由所選的 DeployedModel 提供服務，並覆寫 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.traffic_split`。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#google.cloud.aiplatform.v1beta1.PredictionService.Explain` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `explanations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation`)`` 模型 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictResponse#FIELDS.predictions` 的解說。

其元素數量與要解說的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#body.request_body.FIELDS.instances` 相同。
`concurrentExplanations` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#ConcurrentExplanation`))`` 此欄位會儲存與預設解說策略／方法平行執行的解說結果。
`deployedModelId` `string` 提供此解說服務的 Endpoint DeployedModel 的 ID。
`predictions[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 作為預測呼叫輸出的預測結果。與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictResponse#FIELDS.predictions` 相同。

| JSON 表示法 |
|---|
| ``` { "explanations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation`) } ], "concurrentExplanations": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#ConcurrentExplanation`) }, ... }, "deployedModelId": string, "predictions": [ value ] } ``` |

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.explain`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ExplanationSpecOverride

可在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#google.cloud.aiplatform.v1beta1.PredictionService.Explain` 呼叫時覆寫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec` 項目。
欄位 `parameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters`)`` 要覆寫的參數。請注意，歸因方法無法變更。若未指定，則不覆寫任何參數。
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#ExplanationMetadataOverride`)`` 要覆寫的中繼資料。若未指定，則不覆寫任何中繼資料。
`examplesOverride` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#ExamplesOverride`)`` 以範例為基礎的解說參數覆寫。

| JSON 表示法 |
|---|
| ``` { "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#ExplanationMetadataOverride`) }, "examplesOverride": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#ExamplesOverride`) } } ``` |

## ExplanationMetadataOverride

可在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#google.cloud.aiplatform.v1beta1.PredictionService.Explain` 呼叫時覆寫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata` 項目。
欄位 `inputs` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#InputMetadataOverride`))`` 必填。覆寫特徵的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata.FIELDS.inputs`。鍵是要覆寫的特徵名稱。此處指定的鍵必須存在於要覆寫的輸入中繼資料中。若此處未指定某個特徵，則不覆寫該特徵對應的輸入中繼資料。

| JSON 表示法 |
|---|
| ``` { "inputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#InputMetadataOverride`) }, ... } } ``` |

## InputMetadataOverride

要覆寫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata` 項目。
欄位 `inputBaselines[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 此特徵的基準輸入。

這會覆寫對應特徵輸入中繼資料的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata` 物件的 `input_baseline` 欄位。若未指定，則不覆寫原始基準。

| JSON 表示法 |
|---|
| ``` { "inputBaselines": [ value ] } ``` |

## ExamplesOverride

以範例為基礎的解說覆寫。
欄位 `neighborCount` `integer` 要傳回的鄰近項目數量。
`crowdingCount` `integer` 要傳回的具有相同擁擠標籤的鄰近項目數量。
`restrictions[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#ExamplesRestrictionsNamespace`)`` 將產生的最近鄰近項目限制為符合這些限制條件。
`returnEmbeddings` `boolean` 若為 true，則傳回嵌入向量，而非鄰近項目。
`dataFormat` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#DataFormat`)`` 每次呼叫所提供資料的格式。

| JSON 表示法 |
|---|
| ``` { "neighborCount": integer, "crowdingCount": integer, "restrictions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#ExamplesRestrictionsNamespace`) } ], "returnEmbeddings": boolean, "dataFormat": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#DataFormat`) } ``` |

## ExamplesRestrictionsNamespace

以範例為基礎的解說覆寫的限制命名空間。
欄位 `namespaceName` `string` 命名空間名稱。
`allow[]` `string` 允許的標籤清單。
`deny[]` `string` 拒絕的標籤清單。

| JSON 表示法 |
|---|
| ``` { "namespaceName": string, "allow": [ string ], "deny": [ string ] } ``` |

## DataFormat

資料格式列舉。

| 列舉 ||
|---|---|
| `DATA_FORMAT_UNSPECIFIED` | 未指定的格式。不得使用。 |
| `INSTANCES` | 提供的資料是一組模型輸入。 |
| `EMBEDDINGS` | 提供的資料是一組嵌入向量。 |

## ConcurrentExplanation

此訊息是將並行解說分組在一起的包裝訊息。
欄位 `explanations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation`)`` 模型 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictResponse#FIELDS.predictions` 的解說。

其元素數量與要解說的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#body.request_body.FIELDS.instances` 相同。

| JSON 表示法 |
|---|
| ``` { "explanations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation`) } ] } ``` |
