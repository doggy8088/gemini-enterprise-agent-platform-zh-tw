---
title: "TextExtractionPredictionInstance"
original_title: "TextExtractionPredictionInstance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextExtractionPredictionInstance"
lastmod: "2026-06-09T17:57:20+00:00"
---

# TextExtractionPredictionInstance

文字擷取的預測輸入格式。
欄位 `content` `string` 要據以進行預測的文字片段。
`mimeType` `string` 文字片段的 MIME 類型。支援的 MIME 類型如下所列。- text/plain
`key` `string` 此欄位僅用於批次預測。若提供 key，批次預測結果將對應至此 key。若省略，批次預測結果將包含整個輸入執行個體。Agent Platform 不會檢查請求中的 key 是否重複，因此呼叫端須自行確保 key 唯一。

| JSON 表示法 |
|---|
| ``` { "content": string, "mimeType": string, "key": string } ``` |
