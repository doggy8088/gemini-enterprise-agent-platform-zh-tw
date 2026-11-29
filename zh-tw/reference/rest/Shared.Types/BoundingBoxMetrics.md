---
title: "BoundingBoxMetrics"
original_title: "BoundingBoxMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/BoundingBoxMetrics"
lastmod: "2026-06-09T17:56:54+00:00"
---

# BoundingBoxMetrics

針對單一交集聯集 (intersection-over-union) 閾值和多個標籤比對信賴度閾值的邊界框比對模型指標。
欄位 `confidenceMetrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/BoundingBoxMetrics#ConfidenceMetrics`)`` 每個標籤比對 confidenceThreshold（從 0.05、0.10、…、0.95、0.96、0.97、0.98、0.99）的指標。精確率-召回率曲線由此衍生。
`iouThreshold` `number` 用於計算此指標項目的交集聯集閾值。
`meanAveragePrecision` `number` 平均精確度平均值，通常接近 `auPrc`。

| JSON 表示法 |
|---|
| ``` { "confidenceMetrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/BoundingBoxMetrics#ConfidenceMetrics`) } ], "iouThreshold": number, "meanAveragePrecision": number } ``` |

## ConfidenceMetrics

針對單一信賴度閾值的指標。
欄位 `confidenceThreshold` `number` 用於計算指標的信賴度閾值。
`recall` `number` 在指定信賴度閾值下的召回率。
`precision` `number` 在指定信賴度閾值下的精確率。
`f1Score` `number` 召回率與精確率的調和平均數。

| JSON 表示法 |
|---|
| ``` { "confidenceThreshold": number, "recall": number, "precision": number, "f1Score": number } ``` |