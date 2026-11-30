---
title: "方法：projects.locations.publishers.models.predict"
original_title: "Method: projects.locations.publishers.models.predict"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/predict"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.publishers.models.predict

執行線上推論。使用這個方法可對 Google 的生成式 AI 模型，以及部署至 Gemini Enterprise Agent Platform 的自訂模型執行推論。這個方法同時支援生成式 AI 任務（例如圖片產生、虛擬試穿、文字產生與多模態嵌入）和傳統機器學習任務（例如分類與迴歸）。

如要在基礎（未經微調）Gemini 模型上執行推論，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent#google.cloud.aiplatform.v1.PredictionService.GenerateContent`。

### 端點

post `https://{service-endpoint}/v1/{endpoint}:predict`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。請求提供預測服務的發布者模型或端點的資源名稱。對於 Embedding 或 Veo 等 Google 模型，請使用發布者模型格式。對於微調模型或部署至 Agent Platform 端點的其他模型，請使用端點格式。

- 發布者模型格式：`projects/{project}/locations/{location}/publishers/google/models/{model}`
- 端點格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `instances[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 必填。作為預測呼叫輸入的執行個體。DeployedModel 對每次請求支援的執行個體數量可能設有上限；超出上限時，若為 AutoML 模型，預測呼叫會發生錯誤；若為客戶建立的模型，其行為依該模型的說明文件而定。每個執行個體的結構描述取決於請求類型。

- 對於向文字嵌入模型提出的生成式 AI 請求，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextEmbeddingPredictionInstance`
- 對於向多模態嵌入模型提出的生成式 AI 請求，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelInstance`
- 對於向 Veo 模型提出的影片產生請求，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance`
- 對於向已部署自訂模型提出的傳統機器學習請求，任一執行個體的結構描述由該模型的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PredictSchemata#FIELDS.instance_schema_uri` 定義。
`parameters` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 控管預測的參數。參數的結構描述取決於請求類型。

- 對於向文字嵌入模型提出的生成式 AI 請求，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextEmbeddingPredictionParams`
- 對於向多模態嵌入模型提出的生成式 AI 請求，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelParams`
- 對於向 Veo 模型提出的影片產生請求，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelParams`
- 對於向已部署自訂模型提出的傳統機器學習請求，參數的結構描述由該模型的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PredictSchemata#FIELDS.parameters_schema_uri` 定義。
`labels` `map (key: string, value: string)` 選填。僅供 Imagen 計費使用的使用者標籤。只有 Imagen 支援標籤。其他使用情境會忽略此欄位。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PredictResponse` 的執行個體。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).