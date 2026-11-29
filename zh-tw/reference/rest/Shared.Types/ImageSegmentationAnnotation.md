---
title: "ImageSegmentationAnnotation"
original_title: "ImageSegmentationAnnotation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation"
lastmod: "2026-09-01T18:06:28+00:00"
---

影像分割專用的註解詳細資料。
欄位 `annotation` `Union type` 下列為互斥欄位清單。在回應中最多只會設定其中一個欄位：`maskAnnotation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation#MaskAnnotation`)`` 以遮罩為基礎的分割註解。一張影像只能有一個遮罩註解。
`polygonAnnotation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation#PolygonAnnotation`)`` 多邊形註解。
`polylineAnnotation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation#PolylineAnnotation`)`` 折線註解。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // annotation "maskAnnotation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation#MaskAnnotation`) }, "polygonAnnotation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation#PolygonAnnotation`) }, "polylineAnnotation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation#PolylineAnnotation`) } // Union type } ``` |

## MaskAnnotation

以遮罩為基礎的分割註解。
欄位 `maskGcsUri` `string` 指向遮罩影像的 Google Cloud Storage URI。影像必須為 PNG 格式，且大小必須與 DataItem 的影像相同。影像遮罩中的每個像素代表影像 DataItem 中該像素所屬的 AnnotationSpec。每種顏色會根據 annotationSpecColors 對應到一個 AnnotationSpec。
`annotationSpecColors[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AnnotationSpecColor`)`` 此註解的顏色與 AnnotationSpec 之間的對應關係。

| JSON 表示法 |
|---|
| ``` { "maskGcsUri": string, "annotationSpecColors": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AnnotationSpecColor`) } ] } ``` |

## PolygonAnnotation

代表影像中的一個多邊形。
欄位 `vertexes[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation#Vertex`)`` 頂點依序逐一相連，最後一個頂點會連回第一個頂點，以構成一個多邊形。
`annotationSpecId` `string` 此註解所屬 AnnotationSpec 的資源 ID。
`displayName` `string` 此註解所屬 AnnotationSpec 的顯示名稱。

| JSON 表示法 |
|---|
| ``` { "vertexes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation#Vertex`) } ], "annotationSpecId": string, "displayName": string } ``` |

## Vertex

代表影像中的一個二維點。頂點座標經過正規化，相對於原始影像尺寸，範圍為 0 到 1。座標系統的原點 (0,0) 位於影像左上角。x 向右遞增，y 向下遞增。
欄位 `x` `number` 頂點的 X 座標，正規化為 \[0.0, 1.0\]。
`y` `number` 頂點的 Y 座標，正規化為 \[0.0, 1.0\]。

| JSON 表示法 |
|---|
| ``` { "x": number, "y": number } ``` |

## PolylineAnnotation

代表影像中的一條折線。
欄位 `vertexes[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation#Vertex`)`` 頂點依序逐一相連，最後一個頂點不會連回第一個頂點。
`annotationSpecId` `string` 此註解所屬 AnnotationSpec 的資源 ID。
`displayName` `string` 此註解所屬 AnnotationSpec 的顯示名稱。

| JSON 表示法 |
|---|
| ``` { "vertexes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationAnnotation#Vertex`) } ], "annotationSpecId": string, "displayName": string } ``` |
