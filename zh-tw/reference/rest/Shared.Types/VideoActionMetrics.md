---
title: "VideoActionMetrics"
original_title: "VideoActionMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionMetrics"
lastmod: "2026-06-09T17:56:32+00:00"
---

# VideoActionMetrics

針對特定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionMetrics#FIELDS.precision_window_length` 的評估指標。
欄位 `confidenceMetrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionMetrics#ConfidenceMetrics`)`` 每個標籤比對 confidenceThreshold（從 0.05、0.10、…、0.95、0.96、0.97、0.98、0.99）的指標。
`precisionWindowLength` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionMetrics` 是依據此預測時間窗長度計算。如果預測動作的時間戳記落在以真實動作的時間戳記為中心、長度為此特定長度的時間窗內，預測結果會被視為真陽性。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`meanAveragePrecision` `number` 平均精確度平均值。

| JSON 表示法 |
|---|
| ``` { "confidenceMetrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionMetrics#ConfidenceMetrics`) } ], "precisionWindowLength": string, "meanAveragePrecision": number } ``` |

## ConfidenceMetrics

針對單一信賴度閾值的指標。
欄位 `confidenceThreshold` `number` 僅供輸出。用於計算指標的信賴度閾值。
`recall` `number` 僅供輸出。給定信賴度閾值下的召回率。
`precision` `number` 僅供輸出。給定信賴度閾值下的精確率。
`f1Score` `number` 僅供輸出。召回率與精確率的調和平均數。

| JSON 表示法 |
|---|
| ``` { "confidenceThreshold": number, "recall": number, "precision": number, "f1Score": number } ``` |
