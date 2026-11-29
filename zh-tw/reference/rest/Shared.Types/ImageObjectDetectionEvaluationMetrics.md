---
title: "ImageObjectDetectionEvaluationMetrics"
original_title: "ImageObjectDetectionEvaluationMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageObjectDetectionEvaluationMetrics"
lastmod: "2026-06-09T17:57:02+00:00"
---

# ImageObjectDetectionEvaluationMetrics

影像物件偵測評估結果的指標。
欄位 `boundingBoxMetrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/BoundingBoxMetrics`)`` 針對每個交集聯集閾值 0.05、0.10、…、0.95、0.96、0.97、0.98、0.99，以及每個標籤信賴度閾值 0.05、0.10、…、0.95、0.96、0.97、0.98、0.99 配對的邊界框比對指標。
`evaluatedBoundingBoxCount` `integer` 建立此評估所用的 ground truth 中邊界框的總數（即加總所有影像）。
`boundingBoxMeanAveragePrecision` `number` 邊界框評估的單一指標：對所有 `boundingBoxMetricsEntries` 取平均的 `meanAveragePrecision`。

| JSON 表示法 |
|---|
| ``` { "boundingBoxMetrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/BoundingBoxMetrics`) } ], "evaluatedBoundingBoxCount": integer, "boundingBoxMeanAveragePrecision": number } ``` |
