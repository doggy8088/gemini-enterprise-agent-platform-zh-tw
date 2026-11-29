---
title: "ImageClassificationPredictionParams"
original_title: "ImageClassificationPredictionParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageClassificationPredictionParams"
lastmod: "2026-06-09T17:56:40+00:00"
---

# ImageClassificationPredictionParams

圖片分類的預測模型參數。
欄位 `confidenceThreshold` `number` 模型只會傳回信心分數至少達到此值的預測結果。預設值為 0.0
`maxPredictions` `integer` 模型每個執行個體最多只會傳回這麼多個依信心分數排序的頂尖預測結果。如果這個數字非常大，模型可能會傳回較少的預測結果。預設值為 10。

| JSON 表示法 |
|---|
| ``` { "confidenceThreshold": number, "maxPredictions": integer } ``` |