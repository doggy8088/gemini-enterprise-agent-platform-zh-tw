---
title: "RetrieveMemoriesResponse"
original_title: "RetrieveMemoriesResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveMemoriesResponse"
lastmod: "2026-07-02T09:36:04+00:00"
---

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/retrieve#google.cloud.aiplatform.v1beta1.MemoryBankService.RetrieveMemories` 的回應訊息。
欄位 `retrievedMemories[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveMemoriesResponse#RetrievedMemory`)`` 已擷取的記憶。
`nextPageToken` `string` 可做為 `pageToken` 傳送的 token，以擷取下一頁。如果省略此欄位，表示沒有後續頁面。如果擷取時使用相似度搜尋，則不會設定此 token。

| JSON 表示法 |
|---|
| ``` { "retrievedMemories": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveMemoriesResponse#RetrievedMemory`) } ], "nextPageToken": string } ``` |

## RetrievedMemory

一段已擷取的記憶。
欄位 `memory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories#Memory`)`` 已擷取的 Memory。
`distance` `number` 查詢與已擷取的 Memory 之間的距離。數值越小表示記憶越相似。僅在擷取時使用相似度搜尋時才會設定此欄位。

| JSON 表示法 |
|---|
| ``` { "memory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories#Memory`) }, "distance": number } ``` |
