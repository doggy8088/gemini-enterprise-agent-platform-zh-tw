---
title: "CodeExecutionResult"
original_title: "CodeExecutionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CodeExecutionResult"
lastmod: "2026-07-31T18:03:29+00:00"
---

執行 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content#ExecutableCode` 的結果。

僅在使用 `CodeExecution` 工具時才會產生。
欄位 `outcome` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Outcome`)`` 必填。程式碼執行的結果。
`output` `string` 選填。程式碼執行成功時包含 stdout，否則包含 stderr 或其他說明。
`id` `string` 選填。此結果所屬的 `ExecutableCode` 部分的識別碼。只有在對應的 `ExecutableCode` 具有 id 時才會填入。

| JSON 表示法 |
|---|
| ``` { "outcome": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Outcome`), "output": string, "id": string } ``` |