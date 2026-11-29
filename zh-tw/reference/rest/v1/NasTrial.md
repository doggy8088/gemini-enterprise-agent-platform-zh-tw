---
title: "NasTrial"
original_title: "NasTrial"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial"
lastmod: "2026-06-09T17:56:32+00:00"
---

# NasTrial

表示 uCAIP NasJob 試驗。
欄位 `id` `string` 僅供輸出。服務指派給 NasTrial 的識別碼。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial#State`)`` 僅供輸出。NasTrial 的詳細狀態。
`finalMeasurement` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Measurement`)`` 僅供輸出。包含目標值的最終量測結果。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。NasTrial 開始的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。NasTrial 的狀態變更為 `SUCCEEDED` 或 `INFEASIBLE` 的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "id": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial#State`), "finalMeasurement": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Measurement`) }, "startTime": string, "endTime": string } ``` |

## State

描述 NasTrial 的狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定 NasTrial 的狀態。 |
| `REQUESTED` | 表示已請求特定的 NasTrial，但服務尚未提出建議。 |
| `ACTIVE` | 表示服務已提出此 NasTrial 的建議。 |
| `STOPPING` | 表示服務指示 NasTrial 應停止。 |
| `SUCCEEDED` | 表示 NasTrial 已成功完成。 |
| `INFEASIBLE` | 表示不應再次嘗試 NasTrial。當 NasTrial 已完成但缺少 finalMeasurement 時，服務會將其設定為 INFEASIBLE。 |