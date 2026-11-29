---
title: "TrackMetrics"
original_title: "TrackMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TrackMetrics"
lastmod: "2026-06-09T17:56:26+00:00"
---

# TrackMetrics

未實作。針對單一軌跡比對門檻與多個標籤比對信心門檻的軌跡比對模型指標。
欄位 `confidenceMetrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TrackMetrics#ConfidenceMetrics`)`` 各標籤比對 `confidenceThreshold` 的指標，範圍為 0.05、0.10、…、0.95、0.96、0.97、0.98、0.99。精確率-召回率曲線由這些指標推導而得。
`iouThreshold` `number` 用於計算此指標項目的跨影格邊界框交集聯集比門檻值。
`meanTrackingAveragePrecision` `number` 所有信心門檻的平均精確率均值。
`meanBoundingBoxIou` `number` 所有信心門檻的平均邊界框 IoU 均值。
`meanMismatchRate` `number` 所有信心門檻的平均不匹配率均值。

| JSON representation |
|---|
| ``` { "confidenceMetrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TrackMetrics#ConfidenceMetrics`) } ], "iouThreshold": number, "meanTrackingAveragePrecision": number, "meanBoundingBoxIou": number, "meanMismatchRate": number } ``` |

## ConfidenceMetrics

單一信心門檻的指標。
欄位 `confidenceThreshold` `number` 用於計算指標的信心門檻值。
`trackingPrecision` `number` 追蹤精確率。
`trackingRecall` `number` 追蹤召回率。
`boundingBoxIou` `number` 邊界框交集聯集比精確率。用於衡量邊界框彼此重疊的程度（例如完全重疊，或僅略高於 iouThreshold）。
`mismatchRate` `number` 不匹配率，用於衡量追蹤一致性，即執行個體 ID 連續性的正確性。

| JSON representation |
|---|
| ``` { "confidenceThreshold": number, "trackingPrecision": number, "trackingRecall": number, "boundingBoxIou": number, "mismatchRate": number } ``` |
