---
title: "PairwiseTextGenerationEvaluationMetrics"
original_title: "PairwiseTextGenerationEvaluationMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PairwiseTextGenerationEvaluationMetrics"
lastmod: "2026-06-09T17:57:07+00:00"
---

# PairwiseTextGenerationEvaluationMetrics

一般成對文字生成評估結果的指標。
Fields `modelWinRate` `number` 自動評分者判定模型回應較佳的時間百分比。
`baselineModelWinRate` `number` 自動評分者判定基準模型回應較佳的時間百分比。
`humanPreferenceModelWinRate` `number` 人類判定模型回應較佳的時間百分比。
`humanPreferenceBaselineModelWinRate` `number` 人類判定基準模型回應較佳的時間百分比。
`truePositiveCount` `string (https://developers.google.com/discovery/v1/type-format format)` 自動評分者與人類皆判定模型回應較佳的範例數量。
`falsePositiveCount` `string (https://developers.google.com/discovery/v1/type-format format)` 自動評分者選擇模型，但人類偏好基準模型的範例數量。
`falseNegativeCount` `string (https://developers.google.com/discovery/v1/type-format format)` 自動評分者選擇基準模型，但人類偏好模型的範例數量。
`trueNegativeCount` `string (https://developers.google.com/discovery/v1/type-format format)` 自動評分者與人類皆判定模型回應較差的範例數量。
`accuracy` `number` 自動評分者與人類評分者意見一致的案例比例。
`precision` `number` 在自動評分者認為模型回應較佳的所有案例中，自動評分者與人類皆認為模型回應較佳的案例比例。真陽性除以全部陽性。
`recall` `number` 在人類認為模型回應較佳的所有案例中，自動評分者與人類皆認為模型回應較佳的案例比例。
`f1Score` `number` 精確率與召回率的調和平均數。
`cohensKappa` `number` 衡量自動評分者與人類評分者之間一致程度的指標，並將隨機一致的可能性納入考量。

| JSON 表示法 |
|---|
| ``` { "modelWinRate": number, "baselineModelWinRate": number, "humanPreferenceModelWinRate": number, "humanPreferenceBaselineModelWinRate": number, "truePositiveCount": string, "falsePositiveCount": string, "falseNegativeCount": string, "trueNegativeCount": string, "accuracy": number, "precision": number, "recall": number, "f1Score": number, "cohensKappa": number } ``` |
