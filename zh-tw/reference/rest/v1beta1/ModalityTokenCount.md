---
title: "ModalityTokenCount"
original_title: "ModalityTokenCount"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount"
lastmod: "2026-06-09T17:57:11+00:00"
---

# ModalityTokenCount

表示依模態區分的 token 使用量明細。

此訊息用於 \[CountTokensResponse\]\[google.cloud.aiplatform.master.CountTokensResponse\] 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse#UsageMetadata`，以提供每個模態（例如文字、圖片、影片）在請求中使用多少 token 的詳細檢視。這對於多模態模型特別有用，可讓您追蹤並管理計費與配額用途的 token 消耗量。
欄位 `modality` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount#Modality`)`` 此 token 計數適用的模態。
`tokenCount` `integer` 此模態計入的 token 數量。

| JSON 表示法 |
|---|
| ``` { "modality": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount#Modality`), "tokenCount": integer } ``` |

## Modality

`Content` 訊息中 `Part` 的模態。模態是指媒體的類型，例如圖片或影片，用於依 token 計數目的對 `Part` 的內容進行分類。

| 列舉 ||
|---|---|
| `MODALITY_UNSPECIFIED` | 未指定模態時，視為 `TEXT`。 |
| `TEXT` | `Part` 包含純文字。 |
| `IMAGE` | `Part` 包含圖片。 |
| `VIDEO` | `Part` 包含影片。 |
| `AUDIO` | `Part` 包含音訊。 |
| `DOCUMENT` | `Part` 包含文件，例如 PDF。 |
