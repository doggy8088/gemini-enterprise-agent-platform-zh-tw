---
title: "ListMemoriesResponse"
original_title: "ListMemoriesResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ListMemoriesResponse"
lastmod: "2026-07-02T09:36:04+00:00"
---

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/list#google.cloud.aiplatform.v1beta1.MemoryBankService.ListMemories` 的回應訊息。
欄位 `memories[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories#Memory`)`` 所請求頁面中的記憶清單。
`nextPageToken` `string` 一個 token，用於擷取下一頁的結果。傳送至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/list#body.QUERY_PARAMETERS.page_token` 即可取得該頁面。

| JSON 表示法 |
|---|
| ``` { "memories": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories#Memory`) } ], "nextPageToken": string } ``` |
