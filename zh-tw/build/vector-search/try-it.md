---
title: "試用互動示範"
original_title: "Try It"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/try-it"
lastmod: "2026-11-20T00:25:38+00:00"
---

透過 Vector Search 互動示範，體驗最先進向量搜尋技術的強大能力。這個示範運用真實世界的資料集，提供貼近實務的範例，協助您瞭解 Vector Search 的運作方式、探索語意搜尋與混合搜尋，並實際觀看重新排名的運作。只要提交一段關於動物、植物、電商商品或其他物品的簡短描述，剩下的就交給 Vector Search！

> [!NOTE]
> **注意：** 資料集由 [Mercari](https://www.mercari.com/)（美國和日本熱門的線上交易市集）和 [GBIF (Global Biodiversity Information Facility)](https://www.gbif.org/) 提供。

<br />

![Query results using the Vector Search interactive live demo](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/vector-search-try-it-results.png)

## Try it!

在示範中試用各種選項，讓您快速上手 Vector Search，並瞭解向量搜尋技術的基礎知識。

執行方式：

1. 在 **Query** 文字欄位中，描述您要查詢的物品（例如 `vintage 1970s pinball machine`）。或者，按一下 **Generate Query** 自動產生描述。

2. 按一下 **Submit**。

如要進一步瞭解您可以在示範中進行的操作，請參閱[使用者介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt#try-ui)。
<iframe src="https://ac-web-761793285222.us-central1.run.app" title="The Vector Search interactive live demo" style="border: 1.0px solid rgb(112, 112, 121);" height="910" width="780"></iframe>

<br />

## 使用者介面

本節說明使用者介面中可用來控制 Vector Search 傳回結果及其排名方式的設定。

*** ** * ** ***

### Dataset

使用 **Dataset** 下拉式選單，選擇 Vector Search 要針對哪個資料集執行您的查詢。各資料集的詳細資訊請參閱 [資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/try-it.md.txt#datasets)。

![Query results using the Vector Search interactive live demo](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/vector-search-try-it-dataset-dropdown.png)

*** ** * ** ***

### Query

在 **Query** 欄位中，加入一段描述或一或多個關鍵字，指定您希望 Vector Search 尋找的物品。或者，按一下 **Generate Query** 自動產生描述。

![Create or autogenerate a Vector Search query](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/vector-search-try-it-generate-query-submit-cropped.png)

*** ** * ** ***

### Modify

有多個選項可以調整 Vector Search 傳回的結果：

![UI settings for the Vector Search interactive live demo](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/vector-search-try-it-ui-controls.png)

- 按一下 **Rows**，選擇您希望 Vector Search 傳回的搜尋結果數量上限。

- 如果您希望 Vector Search 傳回語意上相似的結果，請選取 **Use dense embeddings**。

- 如果您希望 Vector Search 根據查詢的文字語法傳回結果，請選取 **Use sparse embeddings**。並非所有可用的資料集都支援稀疏嵌入模型。

- 如果您希望 Vector Search 使用混合搜尋，請同時選取 **Use dense embeddings** 和 **Use sparse embeddings**。並非所有資料集都支援這個模型。混合搜尋結合了密集嵌入與稀疏嵌入的元素，可以提升搜尋結果的品質。如要進一步瞭解，請前往[關於混合搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt)。

- 在 **RRF Alpha** 欄位中，輸入 0.0 到 1.0 之間的值，指定 RRF 排名效果。

- 如要重新排名搜尋結果，請從 **Reranking** 下拉式選單中選取 **ranking_api**，或選取 **None** 停用重新排名。

*** ** * ** ***

### Metrics

查詢執行後，系統會提供延遲指標，詳細列出搜尋各個階段完成所需的時間。

![Query metrics for the Vector Search interactive live demo](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/vector-search-try-it-stats.png)

*** ** * ** ***

### 查詢處理流程

處理查詢時，會發生下列事項：

1. **Query embedding generation:** 系統會為指定的查詢文字產生嵌入。

2. **Vector Search query:** 系統會使用 Vector Search 索引執行查詢。

3. **Gemini Enterprise Agent Platform Feature Store fetch:** 系統會使用 Vector Search 傳回的物品 ID 清單，從 Gemini Enterprise Agent Platform Feature Store 讀取特徵（例如物品名稱、描述或圖片 URL）。

4. **Reranking:** 系統會透過排名 API 對擷取到的物品排序，該 API 使用查詢文字、物品名稱和物品描述來計算相關性分數。

### 嵌入

**Multimodal:** 針對物品圖片的多模態語意搜尋。詳情請前往 [What is Multimodal Search: "LLMs with vision" change businesses](https://cloud.google.com/blog/products/ai-machine-learning/multimodal-generative-ai-search)。

**Text (semantic similarity):** 根據語意相似度，針對物品名稱和描述進行文字語意搜尋。如要進一步瞭解，請前往 [Agent Platform Embeddings for Text: Grounding LLMs made easy](https://cloud.google.com/blog/products/ai-machine-learning/how-to-use-grounding-for-your-llms-with-text-embeddings)。

**Text (question-answering):** 針對物品名稱和描述進行文字語意搜尋，並透過 QUESTION_ANSWERING 工作類型提升搜尋品質。這適用於問答類型的應用程式。工作類型嵌入的相關資訊請前往 [Enhancing your gen AI use case with Agent Platform embeddings and task types](https://cloud.google.com/blog/products/ai-machine-learning/improve-gen-ai-search-with-vertex-ai-embeddings-and-task-types)。

**Sparse (Hybrid Search):** 使用 TF-IDF 演算法產生、針對物品名稱和描述的關鍵字（以 token 為基礎）搜尋。詳情請前往[關於混合搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt)。

## 資料集

> [!NOTE]
> **注意：** 資料集由 [Mercari](https://www.mercari.com/)（美國和日本熱門的線上交易市集）和 [GBIF (Global Biodiversity Information Facility)](https://www.gbif.org/) 提供。

互動示範包含多個可供執行查詢的資料集。各資料集在嵌入模型、對稀疏嵌入的支援、嵌入維度和儲存的物品數量方面各有不同。

| Dataset | Embedding Model | Sparse Embedding Model | Embedding Dimensions | Item Count |
|---|---|---|---|---|
| Mercari Multimodal + Sparse embeddings | [Multimodal embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt) | [TF-IDF](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) (item name and description) | 1408 | \~3 million |
| Mercari Text (semantic similarity) + Sparse embeddings | [`text-embedding-005`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt#supported-models) (Task type: SEMANTIC_SIMILARITY) | [TF-IDF](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) (item name and description) | 768 | \~3 million |
| Mercari Text (question answering) + Sparse embeddings | [`text-embedding-005`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt#supported-models) (Task type: QUESTION_ANSWERING) | [TF-IDF](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) (item name and description) | 768 | \~3 million |
| GBIF Flowers Multimodal + Sparse embeddings | [Multimodal embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt) | [TF-IDF](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) (item name and description) | 1408 | \~3.3 million |
| GBIF Animals Multimodal embeddings | [Multimodal embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt) | N/A | 1408 | \~7 million |

## 後續步驟

現在您已熟悉這個示範，可以準備深入瞭解如何使用 Vector Search。

- **[Quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart.md.txt):**
  使用範例資料集，在 30 分鐘內建立並部署索引。

- **[Before you begin](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/setup.md.txt):**
  瞭解如何準備嵌入，以及決定要將索引部署到哪一種端點。
