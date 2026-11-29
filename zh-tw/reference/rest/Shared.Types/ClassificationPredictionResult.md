---
title: "ClassificationPredictionResult"
original_title: "ClassificationPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ClassificationPredictionResult"
lastmod: "2026-06-09T17:57:07+00:00"
---

# ClassificationPredictionResult

圖片與文字分類的預測輸出格式。
欄位 `ids[]` `string (https://developers.google.com/discovery/v1/type-format format)` 已識別的 AnnotationSpec 的資源 ID。
`displayNames[]` `string` 已識別的 AnnotationSpec 的顯示名稱，順序與 ID 相符。
`confidences[]` `number` 模型對預測 ID 正確性的信心值，數值越高表示信心越高。順序與 ID 相符。

| JSON 表示法 |
|---|
| ``` { "ids": [ string ], "displayNames": [ string ], "confidences": [ number ] } ``` |