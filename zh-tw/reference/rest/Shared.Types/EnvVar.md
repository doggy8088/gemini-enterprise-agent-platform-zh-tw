---
title: "EnvVar"
original_title: "EnvVar"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/EnvVar"
lastmod: "2026-06-09T17:57:15+00:00"
---

# EnvVar

代表 Container 或 Python Module 中存在的環境變數。
Fields `name` `string` 必填。環境變數的名稱。必須是有效的 C 識別碼。
`value` `string` 必填。參照 $(VAR_NAME) 的變數會使用容器中先前定義的環境變數以及任何服務環境變數進行展開。若變數無法解析，輸入字串中的參照將保持不變。$(VAR_NAME) 語法可使用兩個 $$ 進行逸出，亦即：$$(VAR_NAME)。逸出的參照絕不會展開，無論變數是否存在。

| JSON 表示法 |
|---|
| ``` { "name": string, "value": string } ``` |
