---
title: "TextEmbedding"
original_title: "TextEmbedding"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextEmbedding"
lastmod: "2026-06-09T17:56:22+00:00"
---

# TextEmbedding

嵌入向量是由浮點數組成的向量（清單），代表文字的語意。嵌入向量可用來比較文字的相似度、分類文字或叢集文字。語意相近的文字會有相近的嵌入向量。
欄位 `values[]` `number` 嵌入向量。向量的大小固定，由用於產生嵌入向量的模型決定。
`statistics` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextEmbedding#Statistics`)`` 關於輸入文字的統計資料。

| JSON 表示法 |
|---|
| ``` { "values": [ number ], "statistics": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextEmbedding#Statistics`) } } ``` |

## Statistics

關於輸入文字的統計資料。
欄位 `tokenCount` `integer` 輸入文字中的 token 數量。
`truncated` `boolean` 輸入文字是否遭到截斷。若為 true，嵌入向量是根據輸入文字遭到截斷後的版本產生。輸入文字長度超過模型的輸入 token 上限時，就可能發生這種情況。

| JSON 表示法 |
|---|
| ``` { "tokenCount": integer, "truncated": boolean } ``` |