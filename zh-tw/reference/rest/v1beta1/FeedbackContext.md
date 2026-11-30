---
title: "FeedbackContext"
original_title: "FeedbackContext"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeedbackContext"
lastmod: "2026-07-07T08:59:22+00:00"
---

意見回饋情境是一種資源，代表與提供意見回饋的對話相關的額外資訊，例如對話記錄、系統指示等。若有提供意見回饋情境，即使原始工作階段已刪除或無法使用，也能將意見回饋與對話建立關聯。
欄位 `name` `string` 識別碼。資源名稱。建立時由伺服器指派。

格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/feedbackEntries/{feedbackEntry}/feedbackContext`
`contextEvents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent`)`` 選填。來自原始工作階段的工作階段事件。

| JSON 表示法 |
|---|
| ``` { "name": string, "contextEvents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent`) } ] } ``` |