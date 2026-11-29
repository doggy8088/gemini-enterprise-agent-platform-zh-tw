---
title: "Outcome"
original_title: "Outcome"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Outcome"
lastmod: "2026-06-09T17:57:02+00:00"
---

# Outcome

程式碼執行的可能結果列舉。

| 列舉 ||
|---|---|
| `OUTCOME_UNSPECIFIED` | 未指定的狀態。不應使用此值。 |
| `OUTCOME_OK` | 程式碼執行已順利完成。`output` 包含 stdout（若有）。 |
| `OUTCOME_FAILED` | 程式碼執行失敗。`output` 包含 stderr 與 stdout（若有）。 |
| `OUTCOME_DEADLINE_EXCEEDED` | 程式碼執行耗時過長，已遭取消。可能會有部分 `output` 存在，也可能沒有。 |
