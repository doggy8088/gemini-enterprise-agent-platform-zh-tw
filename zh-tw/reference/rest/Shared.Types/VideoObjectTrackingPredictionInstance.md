---
title: "VideoObjectTrackingPredictionInstance"
original_title: "VideoObjectTrackingPredictionInstance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoObjectTrackingPredictionInstance"
lastmod: "2026-06-09T17:57:29+00:00"
---

# VideoObjectTrackingPredictionInstance

影片物件追蹤的預測輸入格式。
欄位 `content` `string` 要對其執行預測的影片所在的 Google Cloud Storage 位置。
`mimeType` `string` 影片內容的 MIME 類型。僅支援以下類型：video/mp4 video/avi video/quicktime
`timeSegmentStart` `string` 要對其執行預測的影片時間區段的起始點（含該點）。以自影片開始起算的秒數表示，結尾加上 "s"。允許小數，精確度最高至微秒。
`timeSegmentEnd` `string` 要對其執行預測的影片時間區段的結束點（不含該點）。以自影片開始起算的秒數表示，結尾加上 "s"。允許小數，精確度最高至微秒，也允許 "inf" 或 "Infinity"，表示影片結尾。

| JSON 表示法 |
|---|
| ``` { "content": string, "mimeType": string, "timeSegmentStart": string, "timeSegmentEnd": string } ``` |