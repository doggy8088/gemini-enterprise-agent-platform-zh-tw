---
title: "OutputOptions"
original_title: "OutputOptions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/OutputOptions"
lastmod: "2026-07-22T17:38:06+00:00"
---

輸出圖片的設定選項。
Fields `mimeType` `string` 輸出圖片的 MIME 類型。

支援下列值：

- `image/jpeg`
- `image/png`

若未設定，預設為 `image/png`。
`compressionQuality` `integer` 指定 JPEG 圖片的壓縮品質。可接受的值介於 \[0, 100\] 範圍內。

若未設定，預設為 `75`。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "compressionQuality": integer } ``` |
