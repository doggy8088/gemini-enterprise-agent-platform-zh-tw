---
title: "ImageDataItem"
original_title: "ImageDataItem"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageDataItem"
lastmod: "2026-06-09T17:56:17+00:00"
---

# ImageDataItem

圖片 DataItem 的承載資料。
欄位 `gcsUri` `string` 必要。Google Cloud Storage URI，指向使用者值區中的原始圖片。圖片大小上限為 30MB。
`mimeType` `string` 僅供輸出。圖片內容的 MIME 類型。僅支援下列 MIME 類型的圖片。- image/jpeg - image/gif - image/png - image/webp - image/bmp - image/tiff - image/vnd.microsoft.icon

| JSON 表示法 |
|---|
| ``` { "gcsUri": string, "mimeType": string } ``` |