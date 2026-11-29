---
title: "TabularRegressionPredictionResult"
original_title: "TabularRegressionPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TabularRegressionPredictionResult"
lastmod: "2026-06-09T17:56:58+00:00"
---

# TabularRegressionPredictionResult

表格迴歸的預測輸出格式。
欄位 `value` `number` 迴歸值。
`lowerBound` `number` 預測區間的下限。
`upperBound` `number` 預測區間的上限。
`quantileValues[]` `number` 分位數值。
`quantilePredictions[]` `number` 分位數預測，與 quantileValues 一一對應。

| JSON 表示法 |
|---|
| ``` { "value": number, "lowerBound": number, "upperBound": number, "quantileValues": [ number ], "quantilePredictions": [ number ] } ``` |
