---
title: "Fact"
original_title: "Fact"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Fact"
lastmod: "2026-06-09T17:57:02+00:00"
---

# Fact

用於接地的 fact。
欄位 `query` `string` 用來擷取此 fact 的查詢。
`title` `string` 如果存在，指的是此 fact 的標題。
`uri` `string` 如果存在，此 uri 會連結到此 fact 的來源。
`summary` `string` 如果存在，此 fact 的摘要／片段。
`vectorDistance
(deprecated)` `number`

> [!WARNING]
> This item is deprecated!

如果存在，查詢向量與此 fact 向量之間的距離。
`score` `number` 如果存在，根據底層 Vector DB 與所選的度量類型，score 可能是查詢與 fact 之間的距離或相似度，其範圍取決於度量類型。

例如，如果度量類型為 COSINE_DISTANCE，代表查詢與 fact 之間的距離。距離越大，fact 與查詢的關聯性越低。範圍為 \[0, 2\]，其中 0 代表最相關，2 代表最不相關。
`chunk` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagChunk`)`` 如果存在，chunk 屬性。

| JSON 表示法 |
|---|
| ``` { "query": string, "title": string, "uri": string, "summary": string, "vectorDistance": number, "score": number, "chunk": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagChunk`) } } ``` |
