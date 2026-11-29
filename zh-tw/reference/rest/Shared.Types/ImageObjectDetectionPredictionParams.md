---
title: "ImageObjectDetectionPredictionParams"
original_title: "ImageObjectDetectionPredictionParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageObjectDetectionPredictionParams"
lastmod: "2026-06-09T17:57:29+00:00"
---

# ImageObjectDetectionPredictionParams

影像物件偵測的預測模型參數。
欄位 `confidenceThreshold` `number` 模型僅會傳回信賴度分數至少達到此值的預測。預設值為 0.0。
`maxPredictions` `integer` 模型每個執行個體最多只會傳回這麼多個依信賴度分數排序居前的預測。請注意，傳回的預測數量也受中繼資料的 predictionsLimit 限制。預設值為 10。

| JSON 表示法 |
|---|
| ``` { "confidenceThreshold": number, "maxPredictions": integer } ``` |
