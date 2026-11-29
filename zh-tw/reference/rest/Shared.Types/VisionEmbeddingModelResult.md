---
title: "VisionEmbeddingModelResult"
original_title: "VisionEmbeddingModelResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelResult"
lastmod: "2026-06-09T17:57:20+00:00"
---

# VisionEmbeddingModelResult

大型視覺模型嵌入請求的預測結果。嵌入是以向量表示的資料，例如圖片、文字或影片。此模型產生的嵌入可用於圖片檢索、相似度比較與分類等工作。嵌入向量的維度為 1024。
欄位 `imageEmbedding` ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 根據輸入圖片產生的嵌入。若預測請求包含圖片，系統會填入此欄位。
`textEmbedding` ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 根據輸入文字產生的嵌入。若預測請求包含文字，系統會填入此欄位。
`videoEmbeddings[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelResult#VideoEmbedding`)`` 根據輸入影片產生的嵌入。若預測請求包含影片，系統會填入此欄位。影片會切成 1 秒一段，每段各產生一個嵌入。

| JSON 表示法 |
|---|
| ``` { "imageEmbedding": array, "textEmbedding": array, "videoEmbeddings": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelResult#VideoEmbedding`) } ] } ``` |

## VideoEmbedding

包含影片特定時間區段的嵌入資料。
欄位 `startOffsetSec` `integer` 此嵌入所代表的影片區段開始時間，以影片開頭起算的秒數表示。
`endOffsetSec` `integer` 此嵌入所代表的影片區段結束時間，以影片開頭起算的秒數表示。
`embedding` ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 此影片區段的 1024 維嵌入向量。

| JSON 表示法 |
|---|
| ``` { "startOffsetSec": integer, "endOffsetSec": integer, "embedding": array } ``` |
