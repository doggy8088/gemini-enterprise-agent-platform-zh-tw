---
title: "CodeExecutionCallArguments"
original_title: "CodeExecutionCallArguments"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CodeExecutionCallArguments"
lastmod: "2026-08-01T02:42:00+00:00"
---

要傳遞給程式碼執行的引數。
欄位 `language` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CodeExecutionCallArguments#Language`)`` `code` 的程式設計語言。
`code` `string` 要執行的程式碼。

| JSON 表示法 |
|---|
| ``` { "language": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CodeExecutionCallArguments#Language`), "code": string } ``` |

## Language

產生的程式碼支援的程式設計語言。

| 列舉 ||
|---|---|
| `LANGUAGE_UNSPECIFIED` | 未指定語言。不應使用此值。 |
| `PYTHON` | Python \>= 3.10，可使用 numpy 與 simpy。 |
