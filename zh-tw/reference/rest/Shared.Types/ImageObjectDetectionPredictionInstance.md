---
title: "ImageObjectDetectionPredictionInstance"
original_title: "ImageObjectDetectionPredictionInstance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageObjectDetectionPredictionInstance"
lastmod: "2026-06-09T17:56:26+00:00"
---

# ImageObjectDetectionPredictionInstance

影像物件偵測的預測輸入格式。
欄位 `content` `string` 要據以進行預測的影像位元組或 Cloud Storage URI。
`mimeType` `string` 影像內容的 MIME 類型。僅支援下列 MIME 類型的影像。- image/jpeg - image/gif - image/png - image/webp - image/bmp - image/tiff - image/vnd.microsoft.icon

| JSON 表示法 |
|---|
| ``` { "content": string, "mimeType": string } ``` |
