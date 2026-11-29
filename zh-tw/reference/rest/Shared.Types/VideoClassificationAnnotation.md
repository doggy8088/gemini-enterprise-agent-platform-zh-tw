---
title: "VideoClassificationAnnotation"
original_title: "VideoClassificationAnnotation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoClassificationAnnotation"
lastmod: "2026-06-09T17:56:32+00:00"
---

# VideoClassificationAnnotation

影片分類專用的註解詳細資料。
欄位 `timeSegment` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSegment`)`` 此 Annotation 適用的時間區段，以 TimeSegment 表示。若未設定，此 Annotation 適用於整部影片。
`annotationSpecId` `string` 此 Annotation 所屬的 AnnotationSpec 的資源 ID。
`displayName` `string` 此 Annotation 所屬的 AnnotationSpec 的顯示名稱。

| JSON 表示法 |
|---|
| ``` { "timeSegment": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSegment`) }, "annotationSpecId": string, "displayName": string } ``` |
