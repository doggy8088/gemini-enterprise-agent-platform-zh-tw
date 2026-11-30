---
title: "UrlContextResult"
original_title: "UrlContextResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextResult"
lastmod: "2026-08-01T02:42:00+00:00"
---

URL 上下文的結果。
欄位 `url` `string` 已擷取的 URL。
`status` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextResult#Status`)`` URL 擷取的狀態。

| JSON 表示法 |
|---|
| ``` { "url": string, "status": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextResult#Status`) } ``` |

## Status

URL 擷取的狀態。

| 列舉 ||
|---|---|
| `STATUS_UNSPECIFIED` | 未指定狀態。不應使用此值。 |
| `SUCCESS` | URL 擷取成功。 |
| `ERROR` | URL 擷取因錯誤而失敗。 |
| `PAYWALL` | URL 擷取失敗，因為內容位於付費牆後方。 |
| `UNSAFE` | URL 擷取失敗，因為內容不安全。 |
