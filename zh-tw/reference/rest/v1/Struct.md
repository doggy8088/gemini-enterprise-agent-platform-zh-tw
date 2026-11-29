---
title: "Struct"
original_title: "Struct"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Struct"
lastmod: "2026-11-03T20:07:38+00:00"
---

`Struct` 表示結構化資料值，由對應至動態型別值的欄位組成。
欄位 `fields[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Struct#Field`)`` 動態型別欄位。使用清單而非對應表，因為 LLM 對順序敏感，且我們希望讓使用者完全掌控。

| JSON 表示法 |
|---|
| ``` { "fields": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Struct#Field`) } ] } ``` |

## Field

表示結構中的單一欄位。
欄位 `name` `string` `value` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Value`)``

| JSON 表示法 |
|---|
| ``` { "name": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Value`) } } ``` |