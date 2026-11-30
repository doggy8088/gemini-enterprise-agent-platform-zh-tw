---
title: "RagQuery"
original_title: "RagQuery"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagQuery"
lastmod: "2026-09-01T18:06:28+00:00"
---

用於擷取相關上下文的查詢。
欄位 `similarityTopK
(deprecated)` `integer`

> [!WARNING]
> This item is deprecated!

選填。要擷取的上下文數量。
`ranking
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagQuery#Ranking`)``

> [!WARNING]
> This item is deprecated!

選填。混合式搜尋結果排名的設定。
`ragRetrievalConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#RagRetrievalConfig`)`` 選填。查詢的擷取設定。
`query` `Union type` 用於擷取上下文的查詢。目前僅支援文字查詢。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` `string` 選填。以文字格式表示的查詢，用於取得相關上下文。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "similarityTopK": integer, "ranking": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagQuery#Ranking`) }, "ragRetrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#RagRetrievalConfig`) }, // query "text": string // Union type } ``` |

## Ranking

混合式搜尋結果排名的設定。
欄位 `alpha` `number` 選填。Alpha 值控制密集向量搜尋結果與稀疏向量搜尋結果之間的權重。範圍為 \[0, 1\]，其中 0 表示僅進行稀疏向量搜尋，1 表示僅進行密集向量搜尋。預設值為 0.5，可均等平衡稀疏與密集向量搜尋。

| JSON 表示法 |
|---|
| ``` { "alpha": number } ``` |
