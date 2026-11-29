---
title: "VideoClassificationPredictionResult"
original_title: "VideoClassificationPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoClassificationPredictionResult"
lastmod: "2026-06-09T17:56:50+00:00"
---

# VideoClassificationPredictionResult

影片分類的預測輸出格式。
欄位 `id` `string` 已識別的 AnnotationSpec 的資源 ID。
`displayName` `string` 已識別的 AnnotationSpec 的顯示名稱。
`type` `string` 預測的類型。可透過參數設定請求的類型。可能為以下其中之一：- segment-classification - shot-classification - one-sec-interval-classification
`timeSegmentStart` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 影片時間區段的開始時間（含），該 AnnotationSpec 在此區段中被識別。以自影片開頭起算的秒數表示，小數部分精確至微秒，並在結尾加上 "s"。請注意，對於「segment-classification」預測類型，此值等於輸入執行個體原本的「timeSegmentStart」；對於其他類型，則分別為某個鏡頭或一秒間隔的開始時間。

以秒為單位的持續時間，最多九位小數，結尾為 '`s`'。範例：`"3.5s"`。
`timeSegmentEnd` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 影片時間區段的結束時間（不含），該 AnnotationSpec 在此區段中被識別。以自影片開頭起算的秒數表示，小數部分精確至微秒，並在結尾加上 "s"。請注意，對於「segment-classification」預測類型，此值等於輸入執行個體原本的「timeSegmentEnd」；對於其他類型，則分別為某個鏡頭或一秒間隔的結束時間。

以秒為單位的持續時間，最多九位小數，結尾為 '`s`'。範例：`"3.5s"`。
`confidence` `number` 模型對此預測之修正的信心值，數值越高表示信心越高。

| JSON 表示法 |
|---|
| ``` { "id": string, "displayName": string, "type": string, "timeSegmentStart": string, "timeSegmentEnd": string, "confidence": number } ``` |
