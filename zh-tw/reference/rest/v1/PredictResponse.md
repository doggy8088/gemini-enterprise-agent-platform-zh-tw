---
title: "PredictResponse"
original_title: "PredictResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PredictResponse"
lastmod: "2026-06-09T17:56:45+00:00"
---

# PredictResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict#google.cloud.aiplatform.v1.PredictionService.Predict` 的回應訊息。
欄位 `predictions[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 預測呼叫所輸出的預測結果。每個預測結果的結構描述取決於請求的類型。

- 如為向 Text Embedding 模型提出的生成式 AI 請求，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextEmbeddingPredictionResult`
- 如為向 Multimodal Embedding 模型提出的生成式 AI 請求，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelResult`
- 如為向 Veo 模型提出的影片產生請求，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelResult`
- 如為向已部署的自訂模型提出的傳統機器學習請求，每個預測結果的結構描述由該模型的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PredictSchemata#FIELDS.prediction_schema_uri` 定義。
`deployedModelId` `string` 為這項預測提供服務的 Endpoint 的 DeployedModel 的 ID。
`model` `string` 僅供輸出。這個預測所命中的 DeployedModel 所部署的 Model 的資源名稱。
`modelVersionId` `string` 僅供輸出。這個預測所命中的 DeployedModel 所部署的 Model 的版本 ID。
`modelDisplayName` `string` 僅供輸出。這個預測所命中的 DeployedModel 所部署的 Model 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.display_name`。
`metadata` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 僅供輸出。模型傳回的請求層級中繼資料。中繼資料的類型取決於模型的實作方式。

| JSON 表示法 |
|---|
| ``` { "predictions": [ value ], "deployedModelId": string, "model": string, "modelVersionId": string, "modelDisplayName": string, "metadata": value } ``` |