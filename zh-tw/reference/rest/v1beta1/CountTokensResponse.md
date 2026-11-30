---
title: "CountTokensResponse"
original_title: "CountTokensResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CountTokensResponse"
lastmod: "2026-06-09T17:56:26+00:00"
---

# CountTokensResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/countTokens#google.cloud.aiplatform.v1beta1.PredictionService.CountTokens` 的回應訊息。
欄位 `totalTokens` `integer` 請求中所有執行個體計數的 token 總數。
`totalBillableCharacters` `integer` 請求中所有執行個體計數的計費字元總數。
`promptTokensDetails[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount`)`` 僅供輸出。請求輸入中已處理的模態清單。

| JSON 表示法 |
|---|
| ``` { "totalTokens": integer, "totalBillableCharacters": integer, "promptTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount`) } ] } ``` |
