---
title: "Blob"
original_title: "Blob"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Blob"
lastmod: "2026-06-09T17:57:25+00:00"
---

# Blob

內容 blob。

`blob` 包含特定媒體類型的資料，用於表示圖片、音訊和影片。
欄位 `mimeType` `string` 必填。來源資料的 IANA 標準 MIME 類型。
`data` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。資料的原始位元組。

base64 編碼的字串。
`displayName` `string` 選填。blob 的顯示名稱。用於提供標籤或檔案名稱，以區分不同的 blob。

此欄位僅會在提示詞管理的 `PromptMessage` 中傳回。僅在啟用伺服器端工具（`codeExecution`、`googleSearch` 和 `urlContext`）時，才會在 Gemini 呼叫中使用。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |