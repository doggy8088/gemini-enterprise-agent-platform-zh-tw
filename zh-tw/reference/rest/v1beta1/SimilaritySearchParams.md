---
title: "SimilaritySearchParams"
original_title: "SimilaritySearchParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SimilaritySearchParams"
lastmod: "2026-07-02T09:36:04+00:00"
---

以語意相似度搜尋為基礎的擷取參數。
欄位 `searchQuery` `string` 必填。用於相似度搜尋擷取的查詢。若有提供，則父層 ReasoningEngine 必須已設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#SimilaritySearchConfig`。
`topK` `integer` 選填。要傳回的記憶數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 3 則記憶。最大值為 100；超過 100 的值會被強制設為 100。

| JSON 表示法 |
|---|
| ``` { "searchQuery": string, "topK": integer } ``` |
