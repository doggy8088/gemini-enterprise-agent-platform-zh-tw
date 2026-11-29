---
title: "ImageSegmentationPredictionInstance"
original_title: "ImageSegmentationPredictionInstance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageSegmentationPredictionInstance"
lastmod: "2026-06-09T17:57:34+00:00"
---

# ImageSegmentationPredictionInstance

影像分割的預測輸入格式。
欄位 `content` `string` 用來進行預測的影像位元組。
`mimeType` `string` 影像內容的 MIME 類型。僅支援下列 MIME 類型的影像。- image/jpeg - image/png

| JSON representation |
|---|
| ``` { "content": string, "mimeType": string } ``` |