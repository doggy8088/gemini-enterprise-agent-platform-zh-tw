---
title: "Status"
original_title: "Status"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Status"
lastmod: "2026-11-03T20:07:38+00:00"
---

互動的狀態。

| 列舉 ||
|---|---|
| `UNSPECIFIED` | 預設值。此值未使用。 |
| `IN_PROGRESS` | 互動正在進行中。 |
| `REQUIRES_ACTION` | 互動需要使用者採取動作／提供輸入。 |
| `COMPLETED` | 互動已完成。 |
| `FAILED` | 互動失敗。 |
| `CANCELLED` | 互動已取消。 |
| `INCOMPLETE` | 互動已完成，但包含不完整的結果（例如達到 maxTokens 上限）。 |
| `QUEUED` | 互動已排入佇列，等待處理（例如等待離峰容量）。 |
