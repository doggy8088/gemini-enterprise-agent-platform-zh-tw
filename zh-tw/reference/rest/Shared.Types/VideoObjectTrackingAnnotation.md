---
title: "VideoObjectTrackingAnnotation"
original_title: "VideoObjectTrackingAnnotation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoObjectTrackingAnnotation"
lastmod: "2026-06-09T17:57:11+00:00"
---

# VideoObjectTrackingAnnotation

影片物件追蹤專用的註解詳細資料。
欄位 `timeOffset` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 此註解所對應的影片時間（影格），以自影片開始起算的持續時間表示。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`xMin` `number` 邊界框最左側的座標。
`xMax` `number` 邊界框最右側的座標。
`yMin` `number` 邊界框最上方的座標。
`yMax` `number` 邊界框最下方的座標。
`instanceId` `string (https://developers.google.com/discovery/v1/type-format format)` 物件的執行個體，以正整數表示。用於在不同影格間追蹤同一個物件。
`annotationSpecId` `string` 此 Annotation 所對應的 AnnotationSpec 的資源 ID。
`displayName` `string` 此 Annotation 所對應的 AnnotationSpec 的顯示名稱。

| JSON 表示法 |
|---|
| ``` { "timeOffset": string, "xMin": number, "xMax": number, "yMin": number, "yMax": number, "instanceId": string, "annotationSpecId": string, "displayName": string } ``` |