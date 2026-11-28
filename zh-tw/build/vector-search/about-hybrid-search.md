---
title: "關於混合搜尋"
original_title: "About hybrid search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
> 如要查看混合搜尋的使用範例，
> 請在下列任一環境中執行「Combining Semantic \& Keyword Search: A Hybrid Search Tutorial with Vector Search」筆記本
> ：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/embeddings/hybrid-search.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fhybrid-search.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/embeddings/hybrid-search.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/hybrid-search.ipynb)

Vector Search 支援混合搜尋，這是資訊檢索 (IR) 中一種熱門的架構模式，結合了語意搜尋與關鍵字
搜尋（也稱為以 token 為基礎的搜尋）。透過混合搜尋，開發人員可以
同時運用兩種方法的優勢，有效提升搜尋
品質。

本頁說明混合搜尋、語意搜尋與
以 token 為基礎的搜尋等概念，並包含如何設定以 token 為基礎的
搜尋與混合搜尋的範例：

- [為什麼混合搜尋重要？](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt#why-does-hybrid-search-matter)
- [範例：如何使用以 token 為基礎的搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt#how-to-use-token-based-search)
- [範例：如何使用混合搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt#how-to-use-hybrid-search)
- [開始使用混合搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt#get-started)
- [其他概念](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt#additional-concepts)

## 為什麼混合搜尋重要？

如 [Vector Search
總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview)所述，
使用 Vector Search 的語意搜尋可以透過查詢找出具有語意
相似性的項目。
[影片](https://www.youtube.com/watch?v=mLY2e4n0lKE)

[Gemini Enterprise Agent Platform
Embeddings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings) 等嵌入模型會建立一個向量
空間，作為內容意義的對應圖。每個文字或多模態嵌入都是
這張圖中的一個位置，代表某些內容的意義。舉一個簡化的
範例，當嵌入模型處理一段文字，其中電影占 10%、
音樂占 2%、演員占 30% 時，它可以用嵌入
`[0.1, 0.02, 0.3]` 來表示這段文字。透過 Vector Search，您可以快速找出其
鄰近區域中的其他嵌入。這種依內容意義進行的搜尋稱為
語意搜尋。
![語意搜尋詞彙在意義圖中相對位置的示意圖。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/semantic_search.gif) 語意搜尋詞彙。

運用嵌入與向量搜尋的語意搜尋，能讓 IT 系統像
經驗豐富的圖書館員或店員一樣聰明。嵌入可以用於
將不同的業務資料與其意義連結起來；例如查詢與
搜尋結果、文字與圖片、使用者活動與推薦產品、
英文文字與日文文字，或感測器資料與警示條件。憑藉
這項能力，嵌入的用途非常廣泛。

### 為什麼要結合語意搜尋與關鍵字搜尋？

語意搜尋無法涵蓋資訊
檢索應用程式的所有可能需求，例如 [Retrieval-Augmented Generation
(RAG)](https://console.cloud.google.com/agent-platform/agent-garden/samples/retrieval-augmented-generation)。
語意搜尋只能找出嵌入模型能理解的資料。
例如，含有任意產品編號或 SKU 的查詢或資料集、最近新增的全新產品名稱，以及企業專有的代號，
都無法用語意搜尋處理，因為它們不在嵌入模型的訓練
資料集中。這類資料稱為「領域外」(out of domain) 資料。

在這種情況下，您需要將語意搜尋與關鍵字
（也稱為以 token 為基礎的）搜尋結合，形成混合搜尋。透過混合搜尋，
您可以同時運用語意與以 token 為基礎的搜尋，達到更高的
搜尋品質。

最熱門的混合搜尋系統之一就是 Google 搜尋。該
服務除了以 token 為基礎的關鍵字搜尋
演算法外，還在 [2015 年導入了採用 RankBrain
模型的語意搜尋](https://blog.google/products/search/how-ai-powers-great-search-results/)。隨著混合搜尋的導入，Google 搜尋
得以同時滿足依意義搜尋與依關鍵字搜尋這兩項
需求，大幅提升搜尋品質。

過去，建立混合搜尋引擎是一項複雜的工作。就像
Google 搜尋一樣，您必須建構並營運兩種不同的
搜尋引擎（語意搜尋與以 token 為基礎的搜尋），還要合併並排名
兩者的結果。透過 Vector Search 對混合搜尋的支援，您可以
用單一 Vector Search 索引建立自己的混合搜尋系統，
並依您的業務需求自訂。

### 以 token 為基礎的搜尋如何運作

Vector Search 中以 token 為基礎的搜尋如何運作？在將
文字[拆分為
tokens](https://huggingface.co/docs/transformers/en/tokenizer_summary)（例如單字或子詞）之後，您可以使用
熱門的稀疏嵌入演算法，例如
[TF-IDF](https://en.wikipedia.org/wiki/Tf%E2%80%93idf)、[BM25](https://en.wikipedia.org/wiki/Okapi_BM25) 或
[SPLADE](https://en.wikipedia.org/wiki/Learned_sparse_retrieval)，為文字產生稀疏嵌入。

稀疏嵌入的簡化說明是：它們是
代表每個單字或子詞在文字中出現次數的向量。
典型的稀疏嵌入不會考慮文字的語意。
![稀疏嵌入](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/sparse_embeddings.png) 稀疏嵌入。

文字中可能用到數千個不同的單字。因此，這種嵌入
通常有數萬個維度，其中只有少數維度
具有非零值。這就是它們被稱為「稀疏」嵌入的原因。
它們的大多數值都是零。這個稀疏嵌入空間就像關鍵字的對應圖，
類似書籍的索引。

在這個稀疏嵌入空間中，您可以透過查看
查詢嵌入的鄰近區域，找出相似的嵌入。這些嵌入在
其文字所用關鍵字的分布上相似。
![相似關鍵字在意義圖中彼此接近的示意圖。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/token_search.gif) Token 搜尋詞彙。

這就是使用稀疏嵌入進行以 token 為基礎的搜尋的基本機制。
透過 Vector Search 的混合搜尋，您可以將稠密與稀疏
嵌入混合到單一向量索引中，並使用稠密嵌入、
稀疏嵌入或兩者來執行查詢。其結果是語意搜尋與
以 token 為基礎的搜尋結果的結合。

與採用[倒排
索引](https://en.wikipedia.org/wiki/Inverted_index)設計的以 token 為基礎的
搜尋引擎相比，混合搜尋還能提供更低的查詢延遲。就像用於語意搜尋的向量搜尋一樣，每個使用
稠密或稀疏嵌入的查詢都能在毫秒內完成，即使面對數百萬
或數十億個項目也是如此。

## 範例：如何使用以 token 為基礎的搜尋

為了說明如何使用以 token 為基礎的搜尋，下列各節包含
產生稀疏嵌入並在 Vector Search 上用它們建立索引的程式碼
範例。

如要試用這段範例程式碼，請使用這本筆記本：[Combining Semantic \& Keyword Search:
A Hybrid Search Tutorial with Gemini Enterprise Agent Platform
Vector Search](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/hybrid-search.ipynb)。

第一步是準備一個資料檔案，依據[輸入資料格式與
結構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/format-structure)所述的資料格式，為稀疏
嵌入建立索引。

以 JSON 表示，資料檔案如下所示：

```json
{"id": "3", "sparse_embedding": {"values": [0.1, 0.2], "dimensions": [1, 4]}}
{"id": "4", "sparse_embedding": {"values": [-0.4, 0.2, -1.3], "dimensions": [10, 20, 30]}}
```

每個項目都應有一個 `sparse_embedding` 屬性，其中包含 `values` 與
`dimensions` 屬性。稀疏嵌入有數千個維度，只有
少數非零值。這種資料格式效率很高，因為它只包含
非零值及其在空間中的位置。

### 準備範例資料集

作為範例資料集，我們將使用 [Google Merch
Shop](https://shop.merch.google/) 資料集，其中約有 200 列
Google 品牌商品。

    0                          Google Sticker
    1                    Google Cloud Sticker
    2                       Android Black Pen
    3                   Google Ombre Lime Pen
    4                    For Everyone Eco Pen
                          ...
    197        Google Recycled Black Backpack
    198    Google Cascades Unisex Zip Sweater
    199    Google Cascades Womens Zip Sweater
    200         Google Cloud Skyline Backpack
    201       Google City Black Tote Backpack

### 準備 TF-IDF 向量器

有了這個資料集，我們將訓練一個向量器，也就是從文字產生稀疏
嵌入的模型。本範例使用 [scikit-learn 中的
TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)，這是一個使用
[TF-IDF 演算法](https://en.wikipedia.org/wiki/Tf%E2%80%93idf)的基本向量器。

```python
from sklearn.feature_extraction.text import TfidfVectorizer

# Make a list of the item titles
corpus = df.title.tolist()

# Initialize TfidfVectorizer
vectorizer = TfidfVectorizer()

# Fit and Transform
vectorizer.fit_transform(corpus)
```

變數 `corpus` 保存 200 個項目名稱的清單，例如「Google
Sticker」或「Chrome Dino Pin」。接著，程式碼透過呼叫
`fit_transform()` 函式將它們傳給向量器。這樣一來，向量器就準備好
產生稀疏嵌入了。

TF-IDF 向量器會嘗試給予資料集中的標誌性單字
（例如「Shirts」或「Dino」）比瑣碎單字（例如「The」、「a」或
「of」）更高的權重，並計算這些標誌性單字在指定
文件中被使用的次數。稀疏嵌入的每個值都代表每個單字根據計數得出的頻率。如要進一步瞭解 TF-IDF，請參閱 [How do TF-IDF and
TfidfVectorizer work?](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search#tf-idf-tfidfvectorizer)。

在本範例中，為了簡化，我們使用基本的單字層級 token 化與 TF-IDF
向量化。在正式開發環境中，您可以依需求為產生稀疏
嵌入選擇任何其他 token 化與向量化選項。對於 tokenizer，在許多情況下，[子詞
tokenizer](https://www.tensorflow.org/text/guide/subwords_tokenizer) 的表現比單字層級
token 化更好，是熱門的選擇。對於向量器，
[BM25](https://en.wikipedia.org/wiki/Okapi_BM25) 作為 TF-IDF 的改良版很受歡迎。
[SPLADE](https://en.wikipedia.org/wiki/Learned_sparse_retrieval) 是另一種熱門的向量化
演算法，會為稀疏嵌入納入一些語意。

### 取得稀疏嵌入

為了讓向量器更容易搭配 Vector Search 使用，我們將定義
一個包裝函式 `get_sparse_embedding()`：

```python
def get_sparse_embedding(text):

  # Transform Text into TF-IDF Sparse Vector
  tfidf_vector = vectorizer.transform([text])

  # Create Sparse Embedding for the New Text
  values = []
  dims = []
  for i, tfidf_value in enumerate(tfidf_vector.data):
    values.append(float(tfidf_value))
    dims.append(int(tfidf_vector.indices[i]))
  return {"values": values, "dimensions": dims}
```

這個函式將參數「text」傳給向量器以產生稀疏
嵌入。然後將它轉換為先前提到的 `{"values": ...., "dimensions": ...}` 格式，
用於建立 Vector Search 稀疏索引。

您可以測試這個函式：

```python
text_text = "Chrome Dino Pin"
get_sparse_embedding(text_text)
```

這應該會輸出下列稀疏嵌入：

```json
{'values': [0.6756557405747007, 0.5212913389979028, 0.5212913389979028],
 'dimensions': [157, 48, 33]}
```

### 建立輸入資料檔案

在本範例中，我們將為全部 200 個項目產生稀疏嵌入。

```python
items = []
for i in range(len(df)):
  id = i
  title = df.title[i]
  sparse_embedding = get_sparse_embedding(title)
  items.append({"id": id, "title": title, "sparse_embedding": sparse_embedding})
```

這段程式碼為每個項目產生下列內容：

```python
{
  'id': 0,
  'title': 'Google Sticker',
  'sparse_embedding': {
    'values': [0.933008728540452, 0.359853737603667],
    'dimensions': [191, 78]
  }
}
```

接著，將它們儲存為 JSONL 檔案「items.json」，並上傳至 Cloud Storage
值區。

```python
# output as a JSONL file and save to bucket
with open("items.json", "w") as f:
  for item in items:
    f.write(f"{item}\n")
! gcloud storage cp items.json $BUCKET_URI
```

### 在 Vector Search 中建立稀疏嵌入索引

接下來，我們將在 Vector Search 中建立並部署稀疏嵌入索引。
這與 [Vector Search
快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart#create_an_index)中記載的程序相同。

```python
# create Index
my_index = aiplatform.MatchingEngineIndex.create_tree_ah_index(
  display_name = f"vs-hybridsearch-index-{UID}",
  contents_delta_uri = BUCKET_URI,
  dimensions = 768,
  approximate_neighbors_count = 10,
)
```

如要使用索引，您需要建立索引端點。它就像伺服器
執行個體，接受您索引的查詢請求。

```python
# create IndexEndpoint
my_index_endpoint = aiplatform.MatchingEngineIndexEndpoint.create(
  display_name = f"vs-quickstart-index-endpoint-{UID}",
  public_endpoint_enabled = True
)
```

有了索引端點後，透過指定唯一的已部署索引
ID 來部署索引。

```python
DEPLOYED_INDEX_ID = f"vs_quickstart_deployed_{UID}"
```

```python
# deploy the Index to the Index Endpoint
my_index_endpoint.deploy_index(
    index = my_index, deployed_index_id = DEPLOYED_INDEX_ID
)
```

等待部署完成後，我們就可以執行測試查詢了。

### 使用稀疏嵌入索引執行查詢

如要使用稀疏嵌入索引執行查詢，您需要建立一個 `HybridQuery`
物件來封裝查詢文字的稀疏嵌入，如
下列範例所示：

```python
from google.cloud.aiplatform.matching_engine.matching_engine_index_endpoint import HybridQuery

# create HybridQuery
query_text = "Kids"
query_emb = get_sparse_embedding(query_text)
query = HybridQuery(
  sparse_embedding_dimensions=query_emb['dimensions'],
  sparse_embedding_values=query_emb['values'],
)
```

這段範例程式碼使用文字「Kids」作為查詢。現在，使用
`HybridQuery` 物件執行查詢。

```python
# build a query request
response = my_index_endpoint.find_neighbors(
  deployed_index_id=DEPLOYED_INDEX_ID,
  queries=[query],
  num_neighbors=5,
)

# print results
for idx, neighbor in enumerate(response[0]):
  title = df.title[int(neighbor.id)]
  print(f"{title:<40}")
```

這應該會提供如下輸出：

```python
Google Blue Kids Sunglasses
Google Red Kids Sunglasses
YouTube Kids Coloring Pencils
YouTube Kids Character Sticker Sheet
```

在 200 個項目中，結果包含具有關鍵字
「Kids」的項目名稱。

## 範例：如何使用混合搜尋

本範例將以 token 為基礎的搜尋與語意搜尋結合，在 Vector Search 中建立
混合搜尋。

### 如何建立混合索引

如要建立混合索引，每個項目都應同時具有「embedding」（用於稠密
嵌入）與「sparse_embedding」：

```python
items = []
for i in range(len(df)):
  id = i
  title = df.title[i]
  dense_embedding = get_dense_embedding(title)
  sparse_embedding = get_sparse_embedding(title)
  items.append(
    {"id": id, "title": title,
      "embedding": dense_embedding,
      "sparse_embedding": sparse_embedding,}
  )
items[0]
```

`get_dense_embedding()` 函式使用 [Agent Platform
Embedding API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings)，
產生最多 768 個維度的文字嵌入。現在，稠密與稀疏
嵌入結合為下列格式：

```json
{
  "id": 0,
  "title": "Google Sticker",
  "embedding":
    [0.022880317643284798,
    -0.03315234184265137,
    ...
    -0.03309667482972145,
    0.04621824622154236],
  "sparse_embedding": {
    "values": [0.933008728540452, 0.359853737603667],
    "dimensions": [191, 78]
  }
}
```

其餘程序與[範例：如何使用以 token 為基礎的
搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search#how-to-use-token-based-search)相同：將 JSONL 檔案上傳至
Cloud Storage 值區、利用該檔案建立 Vector Search 索引，
並將索引部署至索引端點。

### 執行混合查詢

部署混合索引後，您可以執行混合查詢：

```python
# create HybridQuery
query_text = "Kids"
query_dense_emb = get_dense_embedding(query_text)
query_sparse_emb = get_sparse_embedding(query_text)
query = HybridQuery(
  dense_embedding=query_dense_emb,
  sparse_embedding_dimensions=query_sparse_emb['dimensions'],
  sparse_embedding_values=query_sparse_emb['values'],
  rrf_ranking_alpha=0.5,
)
```

對於查詢文字「Kids」，為這個
單字產生稠密與稀疏嵌入，並將它們封裝至 `HybridQuery` 物件。與
先前的 `HybridQuery` 的差異在於兩個額外參數：`dense_embedding` 與
`rrf_ranking_alpha`。

這次，我們將印出每個項目的距離：

```python
# print results
for idx, neighbor in enumerate(response[0]):
  title = df.title[int(neighbor.id)]
  dense_dist = neighbor.distance if neighbor.distance else 0.0
  sparse_dist = neighbor.sparse_distance if neighbor.sparse_distance else 0.0
  print(f"{title:<40}: dense_dist: {dense_dist:.3f}, sparse_dist: {sparse_dist:.3f}")
```

在每個 `neighbor` 物件中，都有一個 `distance` 屬性，保存
查詢與使用稠密嵌入的項目之間的距離，以及一個 `sparse_distance`
屬性，保存與稀疏嵌入的距離。這些值是
反轉的距離，因此值越高代表距離越短。

透過使用 `HybridQuery` 執行查詢，您會得到下列結果：

    Google Blue Kids Sunglasses             : dense_dist: 0.677, sparse_dist: 0.606
    Google Red Kids Sunglasses              : dense_dist: 0.665, sparse_dist: 0.572
    YouTube Kids Coloring Pencils           : dense_dist: 0.655, sparse_dist: 0.478
    YouTube Kids Character Sticker Sheet    : dense_dist: 0.644, sparse_dist: 0.468
    Google White Classic Youth Tee          : dense_dist: 0.645, sparse_dist: 0.000
    Google Doogler Youth Tee                : dense_dist: 0.639, sparse_dist: 0.000
    Google Indigo Youth Tee                 : dense_dist: 0.637, sparse_dist: 0.000
    Google Black Classic Youth Tee          : dense_dist: 0.632, sparse_dist: 0.000
    Chrome Dino Glow-in-the-Dark Youth Tee  : dense_dist: 0.632, sparse_dist: 0.000
    Google Bike Youth Tee                   : dense_dist: 0.629, sparse_dist: 0.000

除了具有「Kids」關鍵字的以 token 為基礎的搜尋結果外，
還包含語意搜尋結果。例如，「Google White
Classic Youth Tee」之所以被包含，是因為嵌入模型知道「Youth」
與「Kids」在語意上相似。

為了合併以 token 為基礎與語意搜尋結果，混合搜尋使用
[Reciprocal Rank Fusion
(RRF)](https://plg.uwaterloo.ca/%7Egvcormac/cormacksigir09-rrf.pdf)。如要進一步瞭解 RRF 以及如何
指定 `rrf_ranking_alpha` 參數，請參閱 [What is Reciprocal Rank
Fusion?](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search#rrf)。

### 重新排名

RRF 提供一種合併語意與以 token 為基礎的搜尋
結果排名的方法。在許多正式環境的資訊檢索或推薦系統中，
結果會經過進一步的精確排名演算法，也就是所謂的
重新排名。結合 Vector Search 毫秒級的快速檢索與
對結果的精確重新排名，您可以建構
[多階段
系統](https://cloud.google.com/blog/products/ai-machine-learning/scaling-deep-retrieval-tensorflow-two-towers-architecture?e=48754805)，
提供更高的搜尋品質或推薦效能。
![評估數百萬個項目，然後重新排名數百個項目以產生較少數量推薦的管線。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/reranking.png) 重新排名。

[Gemini Enterprise Agent Platform Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking.md.txt) 提供
一種根據查詢文字與
搜尋結果文字之間的一般相關性，使用預先訓練的模型實作排名的方法。[TensorFlow
Ranking](https://www.tensorflow.org/ranking) 也提供
如何設計與訓練學習排名 (LTR) 模型的介紹，用於進階重新排名，
可依各種業務需求自訂。

## 開始使用混合搜尋

下列資源可協助您開始在
Vector Search 中使用混合搜尋。

### 混合搜尋資源

- [Combining Semantic \& Keyword Search: A Hybrid Search Tutorial with
  Gemini Enterprise Agent Platform
  Vector Search](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/hybrid-search.ipynb)：混合搜尋入門範例筆記本
- [輸入資料格式與
  結構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/format-structure)：建立稀疏嵌入索引的輸入資料格式
- [查詢公開索引以取得最近
  鄰居](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-public-endpoint)：如何使用混合搜尋執行查詢
- [Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning
  Methods](https://plg.uwaterloo.ca/%7Egvcormac/cormacksigir09-rrf.pdf)：RRF 演算法的討論

### Vector Search 資源

- [Gemini Enterprise Agent Platform
  Vector Search 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview)
- [Vector Search quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart.md.txt)

## 其他概念

下列各節進一步詳細說明 TF-IDF 與 TfidVectorizer、Reciprocal Rank
Fusion，以及 alpha 參數。

### TF-IDF 與 TfidfVectorizer 如何運作？

`fit_transform()` 函式執行 TF-IDF
演算法的兩個重要程序：

- **Fit**：向量器計算詞彙表中每個詞彙的逆文件頻率 (IDF)
  。IDF 反映一個詞彙在
  整個語料庫中的重要程度。罕見的詞彙會得到較高的 IDF 分數：

  `IDF(t) = log_e(Total number of documents / Number of documents
  containing term t)`
- **Transform**：

  - **Tokenization**：將文件拆分為個別詞彙（單字或片語）
  - **詞彙頻率 (TF) 計算**：計算每個
    詞彙在每份文件中出現的次數，公式如下：

    `TF(t, d) = (Number of times term t appears in document d) / (Total
    number of terms in document d)`
  - **TF-IDF 計算**：將每個詞彙的 TF 與
    預先計算的 IDF 結合，產生 TF-IDF 分數。這個分數代表
    一個詞彙在特定文件中相對於整個
    語料庫的重要性。

    `TF-IDF(t, d) = TF(t, d) * IDF(t)`

    TF-IDF 向量器會嘗試給予資料集中的標誌性單字更高的權重，
    例如「Shirts」或「Dino」，相較於瑣碎的單字，
    例如「The」、「a」或「of」，並計算這些標誌性單字
    在指定文件中被使用的次數。稀疏嵌入的每個值
    都代表每個單字根據計數得出的頻率。

### 什麼是 Reciprocal Rank Fusion？

為了合併以 token 為基礎與語意搜尋結果，混合搜尋使用
[Reciprocal Rank Fusion
(RRF)](https://plg.uwaterloo.ca/%7Egvcormac/cormacksigir09-rrf.pdf)。RRF 是一種
將多個項目的排名清單合併為單一統一
排名的演算法。這是合併來自不同
來源或檢索方法的搜尋結果的熱門技術，特別適用於混合搜尋系統與大型
語言模型。

就 Vector Search 的混合搜尋而言，稠密距離與
稀疏距離是在不同空間中測量的，無法直接互相比較。因此，RRF 能有效合併並排名來自
兩個不同空間的結果。

RRF 的運作方式如下：

1. **倒數排名**：對於排名清單中的每個項目，計算其倒數排名。這表示取項目在清單中位置（排名）的倒數。例如，排名第一的項目倒數排名為 1/1 = 1，排名第二的項目為 1/2 = 0.5。
2. **加總倒數排名**：將每個項目在所有排名清單中的倒數排名加總，得出每個項目的最終分數。
3. **依最終分數排序**：依最終分數由高到低排序項目。分數最高的項目被視為最相關或最重要。

簡而言之，在稠密與稀疏結果中排名都較高的項目，會被
拉到清單頂端。因此，項目「Google Blue Kids Sunglasses」
位於頂端，因為它在稠密與稀疏搜尋結果中排名都較高。
像「Google White Classic Youth Tee」這樣的項目排名較低，因為它們只在
稠密搜尋結果中有排名。

### alpha 參數的行為

如何使用混合搜尋的範例，在建立 `HybridQuery` 物件時將參數 `rrf_ranking_alpha`
設為 0.5。您可以使用下列 `rrf_ranking_alpha`
值，指定稠密與稀疏搜尋結果排名的權重：

- **`1`，或未指定：** 混合搜尋只使用稠密搜尋結果，忽略稀疏搜尋結果。
- **`0`：** 混合搜尋只使用稀疏搜尋結果，忽略稠密搜尋結果。
- **`0` 到 `1`：** 混合搜尋依該值指定的權重合併稠密與稀疏兩者的結果。0.5 表示以相同權重合併。
