---
title: "ImageSegmentationPredictionParams"
original_title: "ImageSegmentationPredictionParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationPredictionParams"
lastmod: "2026-06-09T17:57:02+00:00"
---

# ImageSegmentationPredictionParams

影像分割的預測模型參數。
欄位 `confidenceThreshold` `number` 當模型預測影像像素的類別時，只會針對其信心程度至少達到此值的像素提供預測。所有其他像素都會被歸類為背景。預設值為 0.5。

| JSON representation |
|---|
| ``` { "confidenceThreshold": number } ``` |