---
title: "ForecastingEvaluationMetrics"
original_title: "ForecastingEvaluationMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ForecastingEvaluationMetrics"
lastmod: "2026-06-09T17:56:36+00:00"
---

# ForecastingEvaluationMetrics

預測評估結果的指標。
欄位 `quantileMetrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ForecastingEvaluationMetrics#QuantileMetricsEntry`)`` 各分位數的分位數指標項目。
`rootMeanSquaredError` `number` 均方根誤差（RMSE）。
`meanAbsoluteError` `number` 平均絕對誤差（MAE）。
`meanAbsolutePercentageError` `number` 平均絕對百分比誤差。當真實值中有零時為無限大。
`rSquared` `number` 判定係數，即皮爾森相關係數。當真實值或預測值為常數或接近常數時未定義。
`rootMeanSquaredLogError` `number` 均方根對數誤差。當真實值或預測值中有負值時未定義。
`weightedAbsolutePercentageError` `number` 加權絕對百分比誤差。並未使用權重，這只是該指標的名稱。若實際值總和為零則未定義。若實際值總和為非常小的數字，則會非常大。
`rootMeanSquaredPercentageError` `number` 均方根百分比誤差。MSPE 的平方根。當 MSPE 為負值時未定義／為虛數。

| JSON representation |
|---|
| ``` { "quantileMetrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ForecastingEvaluationMetrics#QuantileMetricsEntry`) } ], "rootMeanSquaredError": number, "meanAbsoluteError": number, "meanAbsolutePercentageError": number, "rSquared": number, "rootMeanSquaredLogError": number, "weightedAbsolutePercentageError": number, "rootMeanSquaredPercentageError": number } ``` |

## QuantileMetricsEntry

分位數損失類型最佳化目標的項目。
欄位 `quantile` `number` 此項目的分位數。
`scaledPinballLoss` `number` 此分位數的縮放 pinball 損失。
`observedQuantile` `number` 這是自訂指標，計算小於該分位數預測值的真實值百分比。僅在 \[optimizationObjective\]\[google.cloud.aiplatform.publicfiles.trainingjob.definition.AutoMlForecastingInputs.optimization_objective\] 為 minimize-quantile-loss 時才會填入，且每個項目對應 \[quantiles\]\[google.cloud.aiplatform.publicfiles.trainingjob.definition.AutoMlForecastingInputs.quantiles\] 中的一個項目。百分比值可用來與作為目標值的分位數值比較。

| JSON representation |
|---|
| ``` { "quantile": number, "scaledPinballLoss": number, "observedQuantile": number } ``` |
