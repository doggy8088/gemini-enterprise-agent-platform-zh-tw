---
title: "RegressionEvaluationMetrics"
original_title: "RegressionEvaluationMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/RegressionEvaluationMetrics"
lastmod: "2026-06-09T17:56:45+00:00"
---

# RegressionEvaluationMetrics

迴歸評估結果的指標。
欄位 `rootMeanSquaredError` `number` 均方根誤差 (RMSE)。
`meanAbsoluteError` `number` 平均絕對誤差 (MAE)。
`meanAbsolutePercentageError` `number` 平均絕對百分比誤差。當真實值中有零時為無限大。
`rSquared` `number` 判定係數，即 Pearson 相關係數。當真實值或預測值為常數或接近常數時未定義。
`rootMeanSquaredLogError` `number` 均方根對數誤差。當真實值或預測值中有負值時未定義。

| JSON 表示法 |
|---|
| ``` { "rootMeanSquaredError": number, "meanAbsoluteError": number, "meanAbsolutePercentageError": number, "rSquared": number, "rootMeanSquaredLogError": number } ``` |