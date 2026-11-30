---
title: "RagChunk"
original_title: "RagChunk"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagChunk"
lastmod: "2026-06-09T17:56:40+00:00"
---

# RagChunk

RagChunk 包含 RagFile 中某個區塊的內容，以及相關的中繼資料。
欄位 `text` `string` 區塊的內容。
`fileId` `string` 該區塊所屬檔案的 ID。
`chunkId` `string` 區塊的 ID。
`pageSpan` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagChunk#PageSpan`)`` 如果已填入，代表區塊在文件中的起始與結束位置。

| JSON 表示法 |
|---|
| ``` { "text": string, "fileId": string, "chunkId": string, "pageSpan": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagChunk#PageSpan`) } } ``` |

## PageSpan

代表區塊在文件中的起始與結束位置。
欄位 `firstPage` `integer` 區塊在文件中開始的頁面。包含該頁。以 1 起算。
`lastPage` `integer` 區塊在文件中結束的頁面。包含該頁。以 1 起算。

| JSON 表示法 |
|---|
| ``` { "firstPage": integer, "lastPage": integer } ``` |
