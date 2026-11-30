---
title: "RagContexts"
original_title: "RagContexts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagContexts"
lastmod: "2026-06-09T17:56:17+00:00"
---

# RagContexts

單一查詢的相關上下文。
欄位 `contexts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagContexts#Context`)`` 其所有上下文。

| JSON 表示法 |
|---|
| ``` { "contexts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagContexts#Context`) } ] } ``` |

## Context

查詢的上下文。
欄位 `sourceUri` `string` 如果檔案是從 Cloud Storage 或 Google Drive 匯入，sourceUri 會是該檔案在 Cloud Storage 或 Google Drive 中的原始檔案 URI；如果檔案是上傳的，sourceUri 會是檔案顯示名稱。
`sourceDisplayName` `string` 檔案顯示名稱。
`text` `string` 文字區塊。
`distance
(deprecated)` `number`

> [!WARNING]
> This item is deprecated!

查詢密集嵌入向量與上下文文字向量之間的距離。
`sparseDistance
(deprecated)` `number`

> [!WARNING]
> This item is deprecated!

查詢稀疏嵌入向量與上下文文字向量之間的距離。
`chunk` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagChunk`)`` 擷取到的區塊的上下文。
`score` `number` 根據底層 Vector DB 與所選的度量類型，score 可能是查詢與上下文之間的距離或相似度，其範圍取決於度量類型。

例如，如果度量類型為 COSINE_DISTANCE，代表查詢與上下文之間的距離。距離越大，上下文與查詢的關聯性越低。範圍為 \[0, 2\]，其中 0 代表最相關，2 代表最不相關。

| JSON 表示法 |
|---|
| ``` { "sourceUri": string, "sourceDisplayName": string, "text": string, "distance": number, "sparseDistance": number, "chunk": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagChunk`) }, "score": number } ``` |
