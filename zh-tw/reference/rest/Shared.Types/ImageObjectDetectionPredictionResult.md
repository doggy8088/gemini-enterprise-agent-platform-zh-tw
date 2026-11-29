---
title: "ImageObjectDetectionPredictionResult"
original_title: "ImageObjectDetectionPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageObjectDetectionPredictionResult"
lastmod: "2026-06-09T17:56:32+00:00"
---

# ImageObjectDetectionPredictionResult

影像物件偵測的預測輸出格式。
欄位 `ids[]` `string (https://developers.google.com/discovery/v1/type-format format)` 已識別之 AnnotationSpec 的資源 ID，依信賴度分數遞減排序。
`displayNames[]` `string` 已識別之 AnnotationSpec 的顯示名稱，順序與 ID 一致。
`confidences[]` `number` 模型對預測 ID 正確性的信賴度，數值越高表示信賴度越高。順序與 ID 一致。
`bboxes[]` ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 邊界框，即影像上標示出找到之 AnnotationSpec 的矩形。順序與 ID 一致。每個邊界框是由 4 個數字 `xMin`、`xMax`、`yMin` 和 `yMax` 組成的陣列，代表該框的極值座標。這些座標相對於影像大小，0,0 點位於影像左上角。

| JSON 表示法 |
|---|
| ``` { "ids": [ string ], "displayNames": [ string ], "confidences": [ number ], "bboxes": [ array ] } ``` |
