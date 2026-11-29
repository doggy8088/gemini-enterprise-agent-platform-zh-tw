---
title: "VideoObjectTrackingPredictionParams"
original_title: "VideoObjectTrackingPredictionParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoObjectTrackingPredictionParams"
lastmod: "2026-06-09T17:56:50+00:00"
---

# VideoObjectTrackingPredictionParams

影片物件追蹤的預測模型參數。
欄位 `confidenceThreshold` `number` 模型僅會傳回信心分數至少達到此值的預測。預設值為 0.0。
`maxPredictions` `integer` 模型每個影片影格最多只會傳回依信心分數排序居前的預測，項數上限為此數值。如果此數值非常大，模型每個影格傳回的預測可能會較少。預設值為 50。
`minBoundingBoxSize` `number` 僅傳回最短邊長度至少達到此值（以影片影格大小的相對值表示）的邊界框。預設值為 0.0。

| JSON 表示法 |
|---|
| ``` { "confidenceThreshold": number, "maxPredictions": integer, "minBoundingBoxSize": number } ``` |