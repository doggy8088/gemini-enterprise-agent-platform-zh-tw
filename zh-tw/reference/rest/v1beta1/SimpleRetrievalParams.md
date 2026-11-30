---
title: "SimpleRetrievalParams"
original_title: "SimpleRetrievalParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SimpleRetrievalParams"
lastmod: "2026-07-02T09:36:04+00:00"
---

簡易（非相似度搜尋）擷取的參數。
欄位 `pageSize` `integer` 選填。要傳回的記憶數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 3 則記憶。最大值為 100；超過 100 的值會被強制設為 100。
`pageToken` `string` 選填。分頁 token，取自先前的 `RetrieveMemories` 呼叫。提供此 token 以擷取下一頁。

| JSON 表示法 |
|---|
| ``` { "pageSize": integer, "pageToken": string } ``` |
