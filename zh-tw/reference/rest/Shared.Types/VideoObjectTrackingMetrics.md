---
title: "VideoObjectTrackingMetrics"
original_title: "VideoObjectTrackingMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoObjectTrackingMetrics"
lastmod: "2026-06-09T17:57:20+00:00"
---

# VideoObjectTrackingMetrics

影片物件追蹤問題的模型評估指標。評估已標記邊界框與已標記軌跡（即共用相同標籤與執行個體 ID 的一連串邊界框）兩者的預測品質。
欄位 `boundingBoxMetrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/BoundingBoxMetrics`)`` 針對每個交集聯集閾值 0.05、0.10、…、0.95、0.96、0.97、0.98、0.99 與每個標籤比對信心門檻 0.05、0.10、…、0.95、0.96、0.97、0.98、0.99 的組合，邊界框的比對指標。
`trackMetrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TrackMetrics`)`` 未實作。針對每個交集聯集閾值 0.05、0.10、…、0.95、0.96、0.97、0.98、0.99 與每個標籤比對信心門檻 0.05、0.10、…、0.95、0.96、0.97、0.98、0.99 的組合，軌跡的比對指標。
`evaluatedFrameCount` `integer` 未實作。用於建立此評估的影片影格數量。
`evaluatedBoundingBoxCount` `integer` 未實作。用於建立此評估的實情資料（ground truth）所包含的邊界框總數（即所有影格加總）。
`evaluatedTrackCount` `integer` 未實作。用於建立此評估的實情資料所包含的軌跡總數（即跨所有影格所見）。
`boundingBoxMeanAveragePrecision` `number` 邊界框評估的單一指標：所有 `boundingBoxMetrics` 的 `meanAveragePrecision` 平均值。
`trackMeanAveragePrecision` `number` 未實作。軌跡準確度評估的單一指標：所有 `trackMetrics` 的 `meanAveragePrecision` 平均值。
`trackMeanBoundingBoxIou` `number` 未實作。軌跡邊界框 IoU 評估的單一指標：所有 `trackMetrics` 的 `meanBoundingBoxIou` 平均值。
`trackMeanMismatchRate` `number` 未實作。追蹤一致性評估的單一指標：所有 `trackMetrics` 的 `meanMismatchRate` 平均值。

| JSON 表示法 |
|---|
| ``` { "boundingBoxMetrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/BoundingBoxMetrics`) } ], "trackMetrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TrackMetrics`) } ], "evaluatedFrameCount": integer, "evaluatedBoundingBoxCount": integer, "evaluatedTrackCount": integer, "boundingBoxMeanAveragePrecision": number, "trackMeanAveragePrecision": number, "trackMeanBoundingBoxIou": number, "trackMeanMismatchRate": number } ``` |