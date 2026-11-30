---
title: "ComputeTokensResponse"
original_title: "ComputeTokensResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ComputeTokensResponse"
lastmod: "2026-06-09T17:56:22+00:00"
---

# ComputeTokensResponse

ComputeTokens RPC 呼叫的回應訊息。
欄位 `tokensInfo[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ComputeTokensResponse#TokensInfo`)`` 輸入的 token 資訊清單。 ComputeTokensRequest 可能包含多個執行個體，每個執行個體各有一個提示詞。我們也需要為具有多個執行個體的請求傳回 token 資訊清單。

| JSON 表示法 |
|---|
| ``` { "tokensInfo": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ComputeTokensResponse#TokensInfo`) } ] } ``` |

## TokensInfo

包含 token 清單與對應的 token ID 清單的 token 資訊。
欄位 `tokens[]` `string (https://developers.google.com/discovery/v1/type-format format)` 輸入的 token 清單。

Base64 編碼的字串。
`tokenIds[]` `string (https://developers.google.com/discovery/v1/type-format format)` 輸入的 token ID 清單。
`role` `string` 選填。對應 Content 中角色的選填欄位。

| JSON 表示法 |
|---|
| ``` { "tokens": [ string ], "tokenIds": [ string ], "role": string } ``` |