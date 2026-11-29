---
title: "ClassificationEvaluationMetrics"
original_title: "ClassificationEvaluationMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ClassificationEvaluationMetrics"
lastmod: "2026-06-09T17:56:32+00:00"
---

# ClassificationEvaluationMetrics

分類評估結果的指標。
欄位 `confidenceMetrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ClassificationEvaluationMetrics#ConfidenceMetrics`)`` 針對每個 `confidenceThreshold`（取值為 0.00,0.05,0.10,...,0.95,0.96,0.97,0.98,0.99）與 `positionThreshold` = INT32_MAX_VALUE 的指標。

ROC 曲線與精確率-召回率曲線，以及其他彙總指標，都是由此衍生而來。`positionThreshold` 其他取值的 confidence metrics 項目也可以提供，但不會據此計算彙總指標。
`confusionMatrix` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix`)`` 評估的混淆矩陣。
`auPrc` `number` 精確率-召回率曲線下面積指標。整體評估採用微平均。
`auRoc` `number` 接收者操作特徵曲線下面積指標。整體評估採用微平均。
`logLoss` `number` 對數損失指標。

| JSON 表示法 |
|---|
| ``` { "confidenceMetrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ClassificationEvaluationMetrics#ConfidenceMetrics`) } ], "confusionMatrix": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix`) }, "auPrc": number, "auRoc": number, "logLoss": number } ``` |

## ConfidenceMetrics

欄位 `confusionMatrix` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix`)`` 此 confidenceThreshold 下評估的混淆矩陣。
`confidenceThreshold` `number` 計算指標時假設模型絕不會傳回分數低於此值的預測結果。
`maxPredictions` `integer` 計算指標時假設模型最多只會傳回這麼多個預測結果（依分數降序排列），但這些預測結果仍須符合 `confidenceThreshold`。
`recall` `number` 給定信心閾值下的召回率（真陽性率）。
`precision` `number` 給定信心閾值下的精確率。
`falsePositiveRate` `number` 給定信心閾值下的偽陽性率。
`f1Score` `number` 召回率與精確率的調和平均數。對於摘要指標，計算的是微平均 F1 分數。
`f1ScoreMicro` `number` 微平均 F1 分數。
`f1ScoreMacro` `number` 巨集平均 F1 分數。
`recallAt1` `number` 針對每個 DataItem，僅考慮預測分數最高且不低於信心閾值的標籤時的召回率（真陽性率）。
`precisionAt1` `number` 針對每個 DataItem，僅考慮預測分數最高且不低於信心閾值的標籤時的精確率。
`falsePositiveRateAt1` `number` 針對每個 DataItem，僅考慮預測分數最高且不低於信心閾值的標籤時的偽陽性率。
`f1ScoreAt1` `number` recallAt1 與 precisionAt1 的調和平均數。
`truePositiveCount` `string (https://developers.google.com/discovery/v1/type-format format)` 模型建立的標籤中與真實標籤相符的數量。
`falsePositiveCount` `string (https://developers.google.com/discovery/v1/type-format format)` 模型建立的標籤中與真實標籤不符的數量。
`falseNegativeCount` `string (https://developers.google.com/discovery/v1/type-format format)` 未被模型建立的標籤比對到的真實標籤數量。
`trueNegativeCount` `string (https://developers.google.com/discovery/v1/type-format format)` 模型未建立的標籤數量；若建立這些標籤，也不會與真實標籤相符。

| JSON 表示法 |
|---|
| ``` { "confusionMatrix": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix`) }, "confidenceThreshold": number, "maxPredictions": integer, "recall": number, "precision": number, "falsePositiveRate": number, "f1Score": number, "f1ScoreMicro": number, "f1ScoreMacro": number, "recallAt1": number, "precisionAt1": number, "falsePositiveRateAt1": number, "f1ScoreAt1": number, "truePositiveCount": string, "falsePositiveCount": string, "falseNegativeCount": string, "trueNegativeCount": string } ``` |