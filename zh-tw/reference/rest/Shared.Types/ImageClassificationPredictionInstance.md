---
title: "ImageClassificationPredictionInstance"
original_title: "ImageClassificationPredictionInstance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageClassificationPredictionInstance"
lastmod: "2026-06-09T17:56:58+00:00"
---

# ImageClassificationPredictionInstance

圖片分類的預測輸入格式。
欄位 `content` `string` 要據以進行預測的圖片位元組或 Cloud Storage URI。
`mimeType` `string` 圖片內容的 MIME 類型。僅支援下列 MIME 類型的圖片。- image/jpeg - image/gif - image/png - image/webp - image/bmp - image/tiff - image/vnd.microsoft.icon

| JSON 表示法 |
|---|
| ``` { "content": string, "mimeType": string } ``` |