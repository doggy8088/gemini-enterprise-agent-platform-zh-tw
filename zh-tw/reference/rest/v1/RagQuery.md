---
title: "RagQuery"
original_title: "RagQuery"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagQuery"
lastmod: "2026-09-01T18:06:28+00:00"
---

用於擷取相關上下文的查詢。
欄位 `ragRetrievalConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#RagRetrievalConfig`)`` 選填。查詢的擷取設定。
`query` `Union type` 用於擷取上下文的查詢。目前僅支援文字查詢。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` `string` 選填。以文字格式表示的查詢，用於取得相關上下文。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "ragRetrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#RagRetrievalConfig`) }, // query "text": string // Union type } ``` |
