---
title: "VideoObjectTrackingPredictionResult"
original_title: "VideoObjectTrackingPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoObjectTrackingPredictionResult"
lastmod: "2026-06-09T17:56:17+00:00"
---

# VideoObjectTrackingPredictionResult

影片物件追蹤的預測輸出格式。
欄位 `id` `string` 已識別的 AnnotationSpec 的資源 ID。
`displayName` `string` 已識別的 AnnotationSpec 的顯示名稱。
`timeSegmentStart` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 已偵測到物件執行個體的影片時間區段的起始點（含該點）。以自影片開始起算的秒數表示，小數精確度最高至微秒，結尾加上 "s"。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`timeSegmentEnd` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 已偵測到物件執行個體的影片時間區段的結束點（含該點）。以自影片開始起算的秒數表示，小數精確度最高至微秒，結尾加上 "s"。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`confidence` `number` 模型對此預測之修正的信心值，數值越高表示信心越高。
`frames[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoObjectTrackingPredictionResult#Frame`)`` 已偵測到單一物件執行個體的影片所有影格。這些影格中的邊界框所標示的是同一個物件。

| JSON 表示法 |
|---|
| ``` { "id": string, "displayName": string, "timeSegmentStart": string, "timeSegmentEnd": string, "confidence": number, "frames": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoObjectTrackingPredictionResult#Frame`) } ] } ``` |

## Frame

欄位 `xMin`、`xMax`、`yMin` 和 `yMax` 指的是邊界框，也就是在影片影格上標示出找到的 AnnotationSpec 的矩形。座標是相對於影格大小的，0,0 點位於影格的左上角。
欄位 `timeOffset` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 已偵測到物件的影片時間（影格）。以自影片開始起算的秒數表示，小數精確度最高至微秒，結尾加上 "s"。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`xMin` `number` 邊界框最左側的座標。
`xMax` `number` 邊界框最右側的座標。
`yMin` `number` 邊界框最上方的座標。
`yMax` `number` 邊界框最下方的座標。

| JSON 表示法 |
|---|
| ``` { "timeOffset": string, "xMin": number, "xMax": number, "yMin": number, "yMax": number } ``` |