---
title: "DynamicRetrievalConfig"
original_title: "DynamicRetrievalConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/DynamicRetrievalConfig"
lastmod: "2026-06-09T17:57:20+00:00"
---

# DynamicRetrievalConfig

描述自訂動態檢索的選項。
Fields `mode` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Mode`)`` 動態檢索中要使用的預測器的模式。
`dynamicThreshold` `number` 選用。動態檢索中要使用的閾值。若未設定，則使用系統預設值。

| JSON 表示法 |
|---|
| ``` { "mode": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Mode`), "dynamicThreshold": number } ``` |
