---
title: "VideoActionRecognitionPredictionResult"
original_title: "VideoActionRecognitionPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionRecognitionPredictionResult"
lastmod: "2026-06-09T17:56:54+00:00"
---

# VideoActionRecognitionPredictionResult

影片動作辨識的預測輸出格式。
欄位 `id` `string` 已識別的 AnnotationSpec 的資源 ID。
`displayName` `string` 已識別的 AnnotationSpec 的顯示名稱。
`timeSegmentStart` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 影片時間區段的開始時間（含），該 AnnotationSpec 在此區段中被識別。以自影片開頭起算的秒數表示，小數部分精確至微秒，並在結尾加上 "s"。

以秒為單位的持續時間，最多九位小數，結尾為 '`s`'。範例：`"3.5s"`。
`timeSegmentEnd` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 影片時間區段的結束時間（不含），該 AnnotationSpec 在此區段中被識別。以自影片開頭起算的秒數表示，小數部分精確至微秒，並在結尾加上 "s"。

以秒為單位的持續時間，最多九位小數，結尾為 '`s`'。範例：`"3.5s"`。
`confidence` `number` 模型對此預測之修正的信心值，數值越高表示信心越高。

| JSON 表示法 |
|---|
| ``` { "id": string, "displayName": string, "timeSegmentStart": string, "timeSegmentEnd": string, "confidence": number } ``` |
