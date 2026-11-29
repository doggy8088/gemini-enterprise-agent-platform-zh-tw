---
title: "VideoActionRecognitionPredictionParams"
original_title: "VideoActionRecognitionPredictionParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionRecognitionPredictionParams"
lastmod: "2026-06-09T17:57:11+00:00"
---

# VideoActionRecognitionPredictionParams

影片動作辨識的預測模型參數。
欄位 `confidenceThreshold` `number` 模型只會傳回信賴度分數至少達到此值的預測結果。預設值為 0.0
`maxPredictions` `integer` 模型每個影片影格最多只會依信賴度分數傳回這麼多個排名靠前的預測結果。如果這個數字非常大，模型每個影格傳回的預測結果可能會較少。預設值為 50。

| JSON 表示法 |
|---|
| ``` { "confidenceThreshold": number, "maxPredictions": integer } ``` |
