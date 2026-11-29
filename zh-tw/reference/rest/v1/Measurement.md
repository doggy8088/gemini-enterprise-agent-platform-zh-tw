---
title: "Measurement"
original_title: "Measurement"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Measurement"
lastmod: "2026-06-09T17:57:25+00:00"
---

# Measurement

表示 Trial 的 Measurement 的訊息。Measurement 包含使用建議的超參數值執行 Trial 後取得的 Metrics。
欄位 `elapsedDuration` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 僅供輸出。截至此次 Measurement 時，Trial 已執行的時間。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`stepCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。機器學習模型已訓練的步數。不得為負數。
`metrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Measurement#Metric`)`` 僅供輸出。使用建議的 Parameter 值評估目標函式後取得的指標清單。

| JSON 表示法 |
|---|
| ``` { "elapsedDuration": string, "stepCount": string, "metrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Measurement#Metric`) } ] } ``` |

## Metric

表示量測結果中某個指標的訊息。
欄位 `metricId` `string` 僅供輸出。Metric 的 ID。Metric 應定義於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#FIELDS.metrics`。
`value` `number` 僅供輸出。此指標的值。

| JSON 表示法 |
|---|
| ``` { "metricId": string, "value": number } ``` |
