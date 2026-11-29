---
title: "TextExtractionAnnotation"
original_title: "TextExtractionAnnotation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextExtractionAnnotation"
lastmod: "2026-06-09T17:57:29+00:00"
---

# TextExtractionAnnotation

文字擷取專用的註解詳細資料。
欄位 `textSegment` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextExtractionAnnotation#TextSegment`)`` 文字內容的片段。
`annotationSpecId` `string` 此 Annotation 所屬 AnnotationSpec 的資源 ID。
`displayName` `string` 此 Annotation 所屬 AnnotationSpec 的顯示名稱。

| JSON 表示法 |
|---|
| ``` { "textSegment": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextExtractionAnnotation#TextSegment`) }, "annotationSpecId": string, "displayName": string } ``` |

## TextSegment

DataItem 內的文字片段。
欄位 `startOffset` `string` 文字片段第一個字元的零基字元索引（從文字開頭起算字元）。
`endOffset` `string` 文字片段結尾之後第一個字元的零基字元索引（從文字開頭起算字元）。`endOffset` 位置的字元不包含在文字片段內。
`content` `string` 片段中的文字內容，僅供輸出使用。

| JSON 表示法 |
|---|
| ``` { "startOffset": string, "endOffset": string, "content": string } ``` |
