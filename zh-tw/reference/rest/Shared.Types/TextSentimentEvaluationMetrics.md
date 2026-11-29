---
title: "TextSentimentEvaluationMetrics"
original_title: "TextSentimentEvaluationMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextSentimentEvaluationMetrics"
lastmod: "2026-06-09T17:56:26+00:00"
---

# TextSentimentEvaluationMetrics

文字情感問題的模型評估指標。
欄位 `confusionMatrix` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix`)`` 評估的混淆矩陣。僅針對 ModelEvaluations 設定，不針對 ModelEvaluationSlices 設定。
`precision` `number` 精確率。
`recall` `number` 召回率。
`f1Score` `number` 召回率與精確率的調和平均數。
`meanAbsoluteError` `number` 平均絕對誤差。僅針對 ModelEvaluations 設定，不針對 ModelEvaluationSlices 設定。
`meanSquaredError` `number` 均方誤差。僅針對 ModelEvaluations 設定，不針對 ModelEvaluationSlices 設定。
`linearKappa` `number` 線性加權 kappa。僅針對 ModelEvaluations 設定，不針對 ModelEvaluationSlices 設定。
`quadraticKappa` `number` 二次加權 kappa。僅針對 ModelEvaluations 設定，不針對 ModelEvaluationSlices 設定。

| JSON 表示法 |
|---|
| ``` { "confusionMatrix": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix`) }, "precision": number, "recall": number, "f1Score": number, "meanAbsoluteError": number, "meanSquaredError": number, "linearKappa": number, "quadraticKappa": number } ``` |
