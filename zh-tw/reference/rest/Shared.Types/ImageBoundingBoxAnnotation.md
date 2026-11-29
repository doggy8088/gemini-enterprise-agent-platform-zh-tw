---
title: "ImageBoundingBoxAnnotation"
original_title: "ImageBoundingBoxAnnotation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageBoundingBoxAnnotation"
lastmod: "2026-06-09T17:56:54+00:00"
---

# ImageBoundingBoxAnnotation

專屬於影像物件偵測的註解詳細資料。
欄位 `annotationSpecId` `string` 此 Annotation 所屬 AnnotationSpec 的資源 ID。
`displayName` `string` 此 Annotation 所屬 AnnotationSpec 的顯示名稱。
`xMin` `number` 邊界框最左側的座標。
`xMax` `number` 邊界框最右側的座標。
`yMin` `number` 邊界框最上方的座標。
`yMax` `number` 邊界框最下方的座標。

| JSON 表示法 |
|---|
| ``` { "annotationSpecId": string, "displayName": string, "xMin": number, "xMax": number, "yMin": number, "yMax": number } ``` |
