---
title: "TaskType"
original_title: "TaskType"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TaskType"
lastmod: "2026-06-09T17:57:15+00:00"
---

# TaskType

代表嵌入向量將用於的下游工作。指定工作類型有助於模型產生針對您的使用案例最佳化的嵌入向量。未來可能會新增工作類型。

| 列舉 ||
|---|---|
| `DEFAULT` | 未指定工作類型。模型將使用適合語意相似度與檢索的預設值。 |
| `RETRIEVAL_QUERY` | 指定所給文字是搜尋／檢索情境中的查詢。請對將用於搜尋文件語料庫的嵌入向量使用此工作類型。 |
| `RETRIEVAL_DOCUMENT` | 指定所給文字是正在搜尋的語料庫中的文件。請對屬於將被搜尋的語料庫的文字使用此工作類型。 |
| `SEMANTIC_SIMILARITY` | 請對語意文字相似度 (STS) 使用此工作類型。這些嵌入向量將彼此比較，以衡量語意相似度。 |
| `CLASSIFICATION` | 指定所給文字將被分類。請使用此工作類型產生嵌入向量，作為分類模型的輸入（例如，將文字分類為垃圾訊息或非垃圾訊息）。 |
| `CLUSTERING` | 指定嵌入向量將用於叢集。請使用此工作類型產生嵌入向量，以將相似的文字分組在一起。 |
| `QUESTION_ANSWERING` | 指定嵌入向量將用於問答。請使用此工作類型為屬於問答系統的文字產生嵌入向量。 |
| `FACT_VERIFICATION` | 指定嵌入向量將用於事實查核。請使用此工作類型為屬於事實查核系統的文字產生嵌入向量。 |
| `CODE_RETRIEVAL_QUERY` | 指定嵌入向量將用於程式碼檢索。請使用此工作類型為將用於搜尋程式碼語料庫的嵌入向量。 |
