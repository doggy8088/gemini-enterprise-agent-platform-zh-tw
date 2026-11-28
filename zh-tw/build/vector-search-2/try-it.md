---
title: "立即試用"
original_title: "Try It"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/try-it"
lastmod: "2026-11-20T00:25:24+00:00"
---

這個互動式展示讓您探索 [Agent Retrieval（前身為 Vector Search 2.0）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview.md.txt)，
也就是 Google Cloud 的全代管向量資料庫。
您可以透過這個展示，在數百萬筆商品清單中進行語意搜尋
（由 [Gemini 自動嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/embeddings/autogenerating-embeddings.md.txt) 驅動）、
關鍵字文字搜尋，或是使用
[Reciprocal Rank Fusion (RRF)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt#rrf)
結合語意搜尋與關鍵字文字搜尋的混合搜尋。搜尋結果還可以重新排名，
重新排名使用的是 [Gemini Enterprise Agent Platform Ranking API](https://cloud.google.com/generative-ai-app-builder/docs/ranking)。

## Agent Retrieval benefits

Vector Search 需要分別產生嵌入、部署索引，
並在 Gemini Enterprise Agent Platform 上使用 Feature Store 管理中繼資料。Agent Retrieval 則提供
資料與嵌入的統一儲存空間、自動產生嵌入的功能，
以及內建的文字搜尋，您無須自行管理基礎架構。

## Try it!

執行方式：

1. 在 **Query** 欄位中，描述您想查詢的項目
   （例如 `vintage 1970s pinball machine`）。或者，點選
   **Generate Query** 自動產生一段描述。

2. 點選 **Submit** 或按下 <kbd>Enter</kbd>。

在展示中試用各種不同選項，搶先了解 Agent Retrieval 與向量搜尋技術的基礎知識。
如需更多資訊，請前往 [User Interface](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/try-it.md.txt#ui)。
<iframe src="https://ac-web2-761793285222.us-central1.run.app" title="The Agent Retrieval interactive live demo" style="border: 1.0px solid rgb(112, 112, 121);" height="910" width="780"></iframe>

## User interface

本節說明 UI 中可用來控制 Agent Retrieval（前身為 Vector Search 2.0）傳回結果及其排名方式的設定。

### Dataset

使用 **Dataset** 下拉式選單，選擇 Agent Retrieval 要針對哪個資料集執行查詢。如需各資料集的資訊，請前往 [Datasets](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/try-it.md.txt#datasets)。

### Query

執行查詢的方式：

1. 點選 **Dataset**，選擇要針對哪個資料集執行查詢。

2. 在 **Query** 欄位中，加入一段描述、提出一個問題，或輸入一或多個
   關鍵字，指定要讓 Agent Retrieval 傳回哪些項目的結果。
   或者，點選 **Generate Query** 自動產生查詢。

3. 執行下列其中一項操作：

   1. 如要傳回語意相似的結果，請選取 **Semantic**。
   2. 如要根據查詢的文字語法傳回結果，請選取 **Text**。
   3. 如要執行混合搜尋，請同時選取 **Semantic** 和 **Text**。
4. 如果您要以語意方式查詢
   **Mercari 3M items (128-dim Gemini text embeddings)** 或
   **Mercari 3M items (768-dim Gemini text embeddings)** 資料集，請點選
   **Query Task Type**，並選取 **QUESTION_ANSWERING** 或
   **RETRIEVAL_QUERY**。

5. 點選 **Submit** 或按下 <kbd>Enter</kbd> 執行查詢。

#### Modify

您可以使用許多選項，調整 Agent Retrieval（前身為 Vector Search 2.0）從查詢傳回的結果。

- 點選 **Rows**，選擇您希望 Agent Retrieval（前身為 Vector Search 2.0）傳回的搜尋結果數量上限。

- 選取 **Semantic**，傳回語意相似的結果。

- 選取 **Text**，根據查詢的文字語法傳回結果。

- 同時選取 **Semantic** 和 **Text**，啟用混合搜尋。

- 選取 **Rerank**，根據搜尋結果與查詢的相關性重新排名。
  如需更多資訊，請參閱 [Improve search and RAG quality with ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking.md.txt)。

- 選取 **Use kNN**，使用 [k-nearest neighbors algorithm](https://en.wikipedia.org/wiki/K-nearest_neighbors_algorithm)
  擷取搜尋結果。由於 kNN 提供 100% 的召回率，
  在偵錯或測試時非常實用。

- 點選 **Query Task Type**，選取要使用的查詢任務類型。這個選項
  只有在使用
  **Mercari 3M items (128-dim Gemini text embeddings)** 和
  **Mercari 3M items (768-dim Gemini text embeddings)** 資料集時才會出現。
  如需查詢任務類型的更多資訊，請前往
  [Choose an embeddings task type](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/embeddings/task-types)。

- 在 **RRF Alpha** 欄位中，輸入 0.0 到 1.0 之間的值，指定
  RRF 排名效果。這個選項只有在混合搜尋（同時選取
  **Semantic** 和 **Text**）時才能使用。

  Alpha 值的意義：

  - `1.0` - 完全依語意（稠密）相似度排名。
  - `0.0` - 完全依關鍵字（稀疏）相關性排名。
  - `0.5` - 排名時給予語意（稠密）相似度與關鍵字（稀疏）相關性相同權重。

  如需更多資訊，請參閱 [What is Reciprocal Rank Fusion?](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt#rrf)

### Metrics

查詢執行完畢後，系統會提供延遲指標，細分
搜尋各個階段完成所需的時間。

包括：

- 來自所有來源的總延遲。
- 產生嵌入並執行向量搜尋所花的時間。
- 如果選取了 **Rerank**，重新排名所花的時間。
- 來自網路和其他來源的總延遲。

## Embeddings

Agent Retrieval 支援以下嵌入類型：

- **Multimodal：** 針對項目圖片的多模態語意搜尋。如需詳細資訊，請前往
  [What is Multimodal Search: "LLMs with vision" change businesses](https://cloud.google.com/blog/products/ai-machine-learning/multimodal-generative-ai-search)。

- **Text (semantic similarity)：** 根據語意相似度，針對項目名稱和
  描述進行的文字語意搜尋。如需瞭解詳情，請前往
  [Vertex AI Embeddings for Text: Grounding LLMs made easy](https://cloud.google.com/blog/products/ai-machine-learning/how-to-use-grounding-for-your-llms-with-text-embeddings)。

- **Text (retrieval document)：** 根據問題或簡短片語進行的非對稱搜尋。如需瞭解詳情，請前往 [Vertex AI Embeddings for Text: Grounding LLMs made easy](https://cloud.google.com/blog/products/ai-machine-learning/how-to-use-grounding-for-your-llms-with-text-embeddings)。

- **Word：** 詞彙層級的語意理解，推論速度極快且
  非常精簡。

## Query process

在 Agent Retrieval 中，查詢程序取決於所執行的搜尋類型
和嵌入模型。

### Semantic and hybrid search

嵌入產生與搜尋在單一 API 呼叫中完成。
Agent Retrieval 會在伺服器端使用
[Collection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt)
的 `vertex_embedding_config` 中指定的模型，自動產生查詢嵌入，
執行搜尋，並傳回附有完整中繼資料的結果，無須
另外擷取 Agent Platform Feature Store 的資料。

### Word2Vec and multimodal

用戶端產生查詢嵌入，並將其傳送至
Agent Retrieval 進行向量搜尋。結果仍包含來自 Collection 的完整中繼資料，
且不需要擷取 Agent Platform Feature Store 的資料。

### Text

Agent Retrieval 會直接執行內建的關鍵字比對。
不會產生嵌入。

## Datasets

> [!NOTE]
> **Note:** 資料集由 [Mercari](https://www.mercari.com/) 提供，Mercari 是在美國和日本都很受歡迎的線上交易市集。

| Dataset | Description | Embedding Model | Embedding Task Type |
|---|---|---|---|
| Mercari 1M items (768-dim Gemini text embeddings) | 使用 Gemini Embedding 2 嵌入模型，分別產生文字和圖片嵌入。這個資料集使用不同的向量欄位，支援文字對文字與文字對圖片搜尋。 | [`gemini-embedding-2-preview`](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/embedding-2) | SEMANTIC_SIMILARITY |
| Mercari 3M items (128-dim Gemini text embeddings) | 嵌入維度數量較少，索引大小和儲存成本也較小。這個資料集的準確率可能低於 Mercari 3M items (768-dim Gemini text embeddings)。 | [`gemini-embedding-001`](https://developers.googleblog.com/gemini-embedding-available-gemini-api/) | RETRIEVAL_DOCUMENT |
| Mercari 3M items (768-dim Gemini text embeddings) | 具有完整維度的嵌入，支援自動嵌入與高文字語意準確率。這個資料集使用 RETRIEVAL_DOCUMENT 進行非對稱的查詢與文件比對。 | [`gemini-embedding-001`](https://developers.googleblog.com/gemini-embedding-available-gemini-api/) | RETRIEVAL_DOCUMENT |
| Mercari 3M items (768-dim Gemini text embeddings, semantic similarity) | 使用 SEMANTIC_SIMILARITY 任務類型進行相似度比對。這個資料集最適合需要「尋找相似項目」功能的使用案例，這類案例中查詢與文件的語意相同。 | [`gemini-embedding-001`](https://developers.googleblog.com/gemini-embedding-available-gemini-api/) | SEMANTIC_SIMILARITY |
| Mercari 3M items (1408-dim Gemini Enterprise Agent Platform multimodal embeddings) | 具有 Gemini Enterprise Agent Platform 多模態嵌入，可將項目圖片編碼以供圖片搜尋使用。 | [`multimodal-embedding-001`](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/embeddings/get-multimodal-embeddings) | N/A |
| Mercari 3M items (100-dim Word2Vec text embeddings) | 使用 Gensim Word2Vec 嵌入模型。這個資料集的推論速度最快。它只提供詞彙層級的語意理解，但非常精簡。 | Gensim [Word2Vec](https://radimrehurek.com/gensim/auto_examples/tutorials/run_word2vec.html) | N/A |

## See also

- [Collections](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt)
- [Indexes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes.md.txt)
- [Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt)
- [Querying Collections for Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query.md.txt)
- [Searching for Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt)
