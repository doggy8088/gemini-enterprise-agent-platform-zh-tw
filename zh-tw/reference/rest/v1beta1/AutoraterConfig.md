---
title: "AutoraterConfig"
original_title: "AutoraterConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig"
lastmod: "2026-06-09T17:57:11+00:00"
---

# AutoraterConfig

自動評分器的設定。這適用於 EvaluateInstances 與 EvaluateDataset。
欄位 `autoraterModel` `string` 選填。要使用的發布者模型或微調自動評分器端點的完整名稱。

發布者模型格式：`projects/{project}/locations/{location}/publishers/*/models/*`

微調模型端點格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`
`generationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#GenerationConfig`)`` 選填。模型產生與輸出的設定選項。
`samplingCount` `integer` 選填。資料集中每個執行個體的取樣數量。若未指定，預設值為 4。最小值為 1，最大值為 32。
`flipEnabled` `boolean` 選填。預設值為 true。是否交換候選回應與基準回應。這僅適用於成對指標。若啟用此選項，也請提供 PairwiseMetricSpec.candidate_response_field_name 與 PairwiseMetricSpec.baseline_response_field_name。算繪 PairwiseMetricSpec.metric_prompt_template 時，候選欄位與基準欄位將針對一半的樣本進行交換，以減少偏差。

| JSON representation |
|---|
| ``` { "autoraterModel": string, "generationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#GenerationConfig`) }, "samplingCount": integer, "flipEnabled": boolean } ``` |
