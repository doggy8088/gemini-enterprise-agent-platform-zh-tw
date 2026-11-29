---
title: "GeminiRequestReadConfig"
original_title: "GeminiRequestReadConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiRequestReadConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

設定如何從多模態資料集讀取 Gemini 請求。
Fields `read_config` `Union type` 資料集的讀取設定。以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `templateConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiRequestReadConfig#GeminiTemplateConfig`)`` 含有預留位置的 Gemini 請求範本。
`assembledRequestColumnName` `string` 選填。資料集資料表中含有已完整組裝好的 Gemini 請求的欄位名稱。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // read_config "templateConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiRequestReadConfig#GeminiTemplateConfig`) }, "assembledRequestColumnName": string // Union type } ``` |

## GeminiTemplateConfig

用於從多模態資料集建立 Gemini 範例的範本設定。
Fields `geminiExample` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample`)`` 必填。將用於組裝請求、以供下游應用程式使用的範本。
`fieldMapping` `map (key: string, value: string)` 必填。範本參數對應至資料集資料表中欄位的對應表。

| JSON 表示法 |
|---|
| ``` { "geminiExample": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample`) }, "fieldMapping": { string: string, ... } } ``` |
