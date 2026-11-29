---
title: "TextExtractionEvaluationMetrics"
original_title: "TextExtractionEvaluationMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextExtractionEvaluationMetrics"
lastmod: "2026-06-09T17:57:07+00:00"
---

# TextExtractionEvaluationMetrics

文字擷取評估結果的指標。
欄位 `confidenceMetrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextExtractionEvaluationMetrics#ConfidenceMetrics`)`` 具有信心閾值的指標。可據此推導精確率-召回率曲線。
`confusionMatrix` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix`)`` 評估的混淆矩陣。僅在 AnnotationSpec 數量不超過 10 的模型上設定。僅針對 ModelEvaluations 設定，不適用於 ModelEvaluationSlices。

| JSON 表示法 |
|---|
| ``` { "confidenceMetrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextExtractionEvaluationMetrics#ConfidenceMetrics`) } ], "confusionMatrix": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix`) } } ``` |

## ConfidenceMetrics

欄位 `confidenceThreshold` `number` 指標的計算假設模型絕不會回傳分數低於此值的預測。
`recall` `number` 給定信心閾值下的召回率（真陽性率）。
`precision` `number` 給定信心閾值下的精確率。
`f1Score` `number` 召回率與精確率的調和平均數。

| JSON 表示法 |
|---|
| ``` { "confidenceThreshold": number, "recall": number, "precision": number, "f1Score": number } ``` |
