---
title: "DirectContentsSource"
original_title: "DirectContentsSource"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectContentsSource"
lastmod: "2026-07-02T09:36:04+00:00"
---

定義可據以產生記憶的內容直接來源。
欄位 `events[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectContentsSource#Event`)`` 必填。用於產生記憶的來源內容（亦即對話紀錄）。

| JSON 表示法 |
|---|
| ``` { "events": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectContentsSource#Event`) } ] } ``` |

## Event

可用於產生記憶的單一段對話。
欄位 `content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。可用於產生記憶的單一段內容。

| JSON 表示法 |
|---|
| ``` { "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } } ``` |
