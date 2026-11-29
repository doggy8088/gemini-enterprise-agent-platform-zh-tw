---
title: "Type"
original_title: "Type"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Type"
lastmod: "2026-06-09T17:57:02+00:00"
---

# Type

識別預留親和性的類型。

| 列舉 ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值。不應使用。 |
| `NO_RESERVATION` | 不使用任何預留容量，僅使用隨選容量。 |
| `ANY_RESERVATION` | 使用任何可用的預留容量，若無可用預留容量則改用隨選容量。 |
| `SPECIFIC_RESERVATION` | 使用特定預留容量。選取此選項時，必須透過 `key` 與 `values` 欄位識別該預留容量。 |
