---
title: "SafetySetting"
original_title: "SafetySetting"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/SafetySetting"
lastmod: "2026-06-09T17:56:45+00:00"
---

# SafetySetting

影響安全性封鎖行為的安全性設定。

`SafetySetting` 由有害內容 `category`（類別）與該類別的 `threshold`（門檻）組成。
欄位 `category` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/HarmCategory`)`` 必填。要封鎖的有害內容類別。
`threshold` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/HarmBlockThreshold`)`` 必填。封鎖內容的門檻。若有害內容的機率高於此門檻，內容將遭到封鎖。
`method` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/SafetySetting#HarmBlockMethod`)`` 選填。封鎖內容的方法。若未指定，預設行為是使用機率分數。

| JSON 表示法 |
|---|
| ``` { "category": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/HarmCategory`), "threshold": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/HarmBlockThreshold`), "method": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/SafetySetting#HarmBlockMethod`) } ``` |

## HarmBlockMethod

封鎖內容的方法。

| 列舉 ||
|---|---|
| `HARM_BLOCK_METHOD_UNSPECIFIED` | 未指定有害內容封鎖方法。 |
| `SEVERITY` | 有害內容封鎖方法同時使用機率分數與嚴重程度分數。 |
| `PROBABILITY` | 有害內容封鎖方法使用機率分數。 |
