---
title: "VideoDataItem"
original_title: "VideoDataItem"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoDataItem"
lastmod: "2026-06-09T17:56:45+00:00"
---

# VideoDataItem

Video DataItem 的承載資料。
欄位 `gcsUri` `string` 必填。Google Cloud Storage URI 指向使用者值區中的原始影片。影片大小上限為 50 GB，長度上限為 3 小時。
`mimeType` `string` 僅供輸出。影片內容的 MIME 類型。僅支援下列 MIME 類型的影片。- video/mp4 - video/avi - video/quicktime

| JSON 表示法 |
|---|
| ``` { "gcsUri": string, "mimeType": string } ``` |