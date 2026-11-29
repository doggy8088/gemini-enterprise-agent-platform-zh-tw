---
title: "TextExtractionPredictionResult"
original_title: "TextExtractionPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextExtractionPredictionResult"
lastmod: "2026-06-09T17:56:36+00:00"
---

# TextExtractionPredictionResult

文字擷取的預測輸出格式。
欄位 `ids[]` `string (https://developers.google.com/discovery/v1/type-format format)` 已識別的 AnnotationSpec 的資源 ID，依信心分數遞減排序。
`displayNames[]` `string` 已識別的 AnnotationSpec 的顯示名稱，順序與 ID 相符。
`textSegmentStartOffsets[]` `string (https://developers.google.com/discovery/v1/type-format format)` 已識別出 AnnotationSpec 的文字區段的起始偏移量（包含在內）。以從文字片段開頭起算的零基字元數表示。
`textSegmentEndOffsets[]` `string (https://developers.google.com/discovery/v1/type-format format)` 已識別出 AnnotationSpec 的文字區段的結束偏移量（包含在內）。以從文字片段開頭起算的零基字元數表示。
`confidences[]` `number` 模型對預測 ID 正確性的信心值，數值越高表示信心越高。順序與 ID 相符。

| JSON 表示法 |
|---|
| ``` { "ids": [ string ], "displayNames": [ string ], "textSegmentStartOffsets": [ string ], "textSegmentEndOffsets": [ string ], "confidences": [ number ] } ``` |
