---
title: "VideoClassificationPredictionInstance"
original_title: "VideoClassificationPredictionInstance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoClassificationPredictionInstance"
lastmod: "2026-06-09T17:57:24+00:00"
---

# VideoClassificationPredictionInstance

影片分類的預測輸入格式。
欄位 `content` `string` 要執行預測的影片所在的 Google Cloud Storage 位置。
`mimeType` `string` 影片內容的 MIME 類型。僅支援以下類型：video/mp4 video/avi video/quicktime
`timeSegmentStart` `string` 要執行預測的影片時間區段的開始時間（含）。以自影片開頭起算的秒數表示，並在結尾加上 "s"。小數部分可精確至微秒。
`timeSegmentEnd` `string` 要執行預測的影片時間區段的結束時間（不含）。以自影片開頭起算的秒數表示，並在結尾加上 "s"。小數部分可精確至微秒，也允許使用 "inf" 或 "Infinity"，表示影片結尾。

| JSON 表示法 |
|---|
| ``` { "content": string, "mimeType": string, "timeSegmentStart": string, "timeSegmentEnd": string } ``` |
