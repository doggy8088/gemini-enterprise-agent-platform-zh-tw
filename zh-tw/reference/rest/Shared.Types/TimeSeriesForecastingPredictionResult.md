---
title: "TimeSeriesForecastingPredictionResult"
original_title: "TimeSeriesForecastingPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSeriesForecastingPredictionResult"
lastmod: "2026-06-09T17:56:22+00:00"
---

# TimeSeriesForecastingPredictionResult

時間序列預測的預測輸出格式。
欄位 `value` `number` 迴歸值。
`quantileValues[]` `number` 分位數值。
`quantilePredictions[]` `number` 分位數預測，與 quantileValues 一一對應。
`tftFeatureImportance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TftFeatureImportance`)`` 僅在啟用 TFT 時使用。

| JSON representation |
|---|
| ``` { "value": number, "quantileValues": [ number ], "quantilePredictions": [ number ], "tftFeatureImportance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TftFeatureImportance`) } } ``` |
