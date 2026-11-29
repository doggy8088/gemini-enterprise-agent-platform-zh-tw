---
title: "Usage"
original_title: "Usage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage"
lastmod: "2026-11-03T20:07:38+00:00"
---

互動請求的 token 使用量統計資料。
欄位 `totalInputTokens` `integer` 提示詞（上下文）中的 token 數量。
`inputTokensByModality[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#ModalityTokens`)`` 依模態細分的輸入 token 使用量。
`totalCachedTokens` `integer` 提示詞快取部分（快取內容）中的 token 數量。
`cachedTokensByModality[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#ModalityTokens`)`` 依模態細分的快取 token 使用量。
`totalOutputTokens` `integer` 所有生成回應的 token 總數。
`outputTokensByModality[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#ModalityTokens`)`` 依模態細分的輸出 token 使用量。
`totalToolUseTokens` `integer` 工具使用提示詞中的 token 數量。
`toolUseTokensByModality[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#ModalityTokens`)`` 依模態細分的工具使用 token 使用量。
`totalThoughtTokens` `integer` 思考模型的思考 token 數量。
`totalTokens` `integer` 互動請求的 token 總數（提示詞 + 回應 + 其他內部 token）。
`groundingToolCount[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#GroundingToolCount`)`` 接地工具計數。

| JSON 表示法 |
|---|
| ``` { "totalInputTokens": integer, "inputTokensByModality": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#ModalityTokens`) } ], "totalCachedTokens": integer, "cachedTokensByModality": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#ModalityTokens`) } ], "totalOutputTokens": integer, "outputTokensByModality": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#ModalityTokens`) } ], "totalToolUseTokens": integer, "toolUseTokensByModality": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#ModalityTokens`) } ], "totalThoughtTokens": integer, "totalTokens": integer, "groundingToolCount": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#GroundingToolCount`) } ] } ``` |

## ModalityTokens

單一回應模態的 token 計數。
欄位 `modality` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#ResponseModality`)`` 與 token 計數相關聯的模態。
`tokens` `integer` 該模態的 token 數量。

| JSON 表示法 |
|---|
| ``` { "modality": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#ResponseModality`), "tokens": integer } ``` |

## ResponseModality

回應的模態。

| 列舉 ||
|---|---|
| `RESPONSE_MODALITY_UNSPECIFIED` | 預設值。此值未使用。 |
| `TEXT` | 表示模型應傳回文字。 |
| `IMAGE` | 表示模型應傳回圖片。 |
| `AUDIO` | 表示模型應傳回音訊。 |
| `VIDEO` | 表示模型應傳回影片。 |
| `DOCUMENT` | 表示模型應傳回文件。 |

## GroundingToolCount

接地工具計數的數量。
欄位 `type` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#Type`)`` 與計數相關聯的接地工具類型。
`count` `integer` 接地工具計數的數量。

| JSON 表示法 |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage#Type`), "count": integer } ``` |

## Type

接地工具的類型。

| 列舉 ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `GOOGLE_SEARCH` | 透過 Google 網頁搜尋與圖片搜尋接地，\& 企業版網路接地。 |
| `GOOGLE_MAPS` | 透過 Google Maps 接地。 |
| `RETRIEVAL` | 透過客戶資料接地，例如 VertexAISearch。 |
