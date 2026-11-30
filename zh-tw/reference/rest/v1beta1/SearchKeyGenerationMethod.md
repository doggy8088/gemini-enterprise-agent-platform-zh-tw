---
title: "SearchKeyGenerationMethod"
original_title: "SearchKeyGenerationMethod"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchKeyGenerationMethod"
lastmod: "2026-09-01T18:06:28+00:00"
---

從對話記錄產生搜尋鍵的選項。
欄位 `method` `Union type` 產生搜尋鍵的方法。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`lastEntry` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchKeyGenerationMethod#LastEntry`)`` 僅使用對話記錄的最後一筆 (`contentsExample.contents`) 作為搜尋鍵。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // method "lastEntry": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchKeyGenerationMethod#LastEntry`) } // Union type } ``` |

## LastEntry

此類型沒有欄位。
僅使用對話記錄的最後一筆作為搜尋鍵的設定。
