---
title: "VideoActionRecognitionAnnotation"
original_title: "VideoActionRecognitionAnnotation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionRecognitionAnnotation"
lastmod: "2026-06-09T17:57:07+00:00"
---

# VideoActionRecognitionAnnotation

影片動作辨識專用的註解詳細資料。
欄位 `timeSegment` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSegment`)`` 此 Annotation 適用於 TimeSegment 所代表的時間區間。如果未設定，Annotation 適用於整部影片。
`annotationSpecId` `string` 此 Annotation 所屬 AnnotationSpec 的資源 ID。
`displayName` `string` 此 Annotation 所屬 AnnotationSpec 的顯示名稱。

| JSON 表示法 |
|---|
| ``` { "timeSegment": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSegment`) }, "annotationSpecId": string, "displayName": string } ``` |
