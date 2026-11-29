---
title: "TextEmbeddingPredictionInstance"
original_title: "TextEmbeddingPredictionInstance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextEmbeddingPredictionInstance"
lastmod: "2026-06-09T17:57:29+00:00"
---

# TextEmbeddingPredictionInstance

文字嵌入的預測輸入格式。嵌入是文字的數值表示法（浮點數向量），可捕捉文字的語義，讓語義搜尋、分類與叢集等任務得以實現。LINT.IfChange
欄位 `content` `string` 要產生嵌入的文字段落，可以是片語、句子或文件。
`title` `string` `content` 欄位中文字段落的標題。如果您要為 `RETRIEVAL_DOCUMENT` 任務類型嵌入文件，提供標題可以提升嵌入的品質。
`taskType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TaskType`)`` 產生出的嵌入將用於的任務。模型會利用這項提示，產生針對您的使用情境最佳化的嵌入。如果未設定，則使用預設任務類型。

| JSON 表示法 |
|---|
| ``` { "content": string, "title": string, "taskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TaskType`) } ``` |
