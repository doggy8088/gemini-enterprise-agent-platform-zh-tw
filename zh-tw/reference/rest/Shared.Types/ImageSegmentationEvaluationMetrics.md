---
title: "ImageSegmentationEvaluationMetrics"
original_title: "ImageSegmentationEvaluationMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationEvaluationMetrics"
lastmod: "2026-06-09T17:56:26+00:00"
---

# ImageSegmentationEvaluationMetrics

影像分割評估結果的指標。
欄位 `confidenceMetricsEntries[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationEvaluationMetrics#ConfidenceMetricsEntry`)`` 針對每個 confidenceThreshold（0.00、0.05、0.10、…、0.95、0.96、0.97、0.98、0.99）的指標。可據此推導精確率-召回率曲線。

| JSON representation |
|---|
| ``` { "confidenceMetricsEntries": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationEvaluationMetrics#ConfidenceMetricsEntry`) } ] } ``` |

## ConfidenceMetricsEntry

欄位 `confusionMatrix` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix`)`` 指定信賴閾值下的混淆矩陣。
`confidenceThreshold` `number` 計算指標時，假設模型絕不會傳回分數低於此值的預測。
`recall` `number` 指定信賴閾值下的召回率（真陽性率）。
`precision` `number` 指定信賴閾值下的精確率。
`diceScoreCoefficient` `number` DSC，即 F1 分數，亦即召回率與精確率的調和平均數。
`iouScore` `number` 交集比聯集（intersection-over-union）分數。衡量 DataItem 上標註的類別遮罩與 ground truth 類別遮罩的重疊程度。

| JSON representation |
|---|
| ``` { "confusionMatrix": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix`) }, "confidenceThreshold": number, "recall": number, "precision": number, "diceScoreCoefficient": number, "iouScore": number } ``` |