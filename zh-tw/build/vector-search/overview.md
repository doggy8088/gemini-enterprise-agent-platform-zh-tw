---
title: "Vector Search 總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview"
lastmod: "2026-11-20T00:25:38+00:00"
---

Vector Search 是強大的向量搜尋引擎，建立在 Google Research 開發的突破性
技術之上。運用
[ScaNN](https://research.google/blog/announcing-scann-efficient-vector-similarity-search/)
演算法，Vector Search 讓您能建構新一代的搜尋與
推薦系統，以及生成式 AI 應用程式。

您可以受益於驅動 Google 核心
產品（包括 Google Search、YouTube 與 Google Play）的同一套研究與技術。
這表示您能獲得值得信賴的擴充性、可用性與效能，
足以處理龐大的資料集，並在全球規模下
提供閃電般快速的結果。透過 Vector Search，您能獲得企業級
解決方案，在自己的應用程式中實現尖端的語意搜尋功能。

|---|---|
| [![Vector Search live demo](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/1._demo1.gif)](https://cloud.google.com/blog/products/ai-machine-learning/multimodal-generative-ai-search) 部落格：[Multimodal search with Vector Search](https://cloud.google.com/blog/products/ai-machine-learning/multimodal-generative-ai-search) | [![Next 24 Infinite Nature Demo](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/infinite-nature-demo.gif)](https://www.youtube.com/watch?v=vJlgiqPupFw) [Next 24 Infinite Nature Demo](https://www.youtube.com/watch?v=vJlgiqPupFw) |
| [![Infinite Fleurs: Discover AI-assisted creativity in full bloom](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/infinite-fleurs-ai-creativity-demo2.gif)](https://cloud.google.com/transform/infinite-fleurs-ai-assisted-creativity-demo-cannes-lions) [Infinite Fleurs: Discover AI-assisted creativity in full bloom](https://cloud.google.com/transform/infinite-fleurs-ai-assisted-creativity-demo-cannes-lions) | [![Vector Search live demo](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/video-one-piece.png)](https://www.youtube.com/watch?v=GbFlYebXtAw) [Experience multimodal AI with manga ONE PIECE](https://www.youtube.com/watch?v=GbFlYebXtAw) |

## 開始使用

[影片](https://www.youtube.com/watch?v=YlAWtEAJl9g)

[Vector Search 互動式示範](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/try-it.md.txt)：
查看即時示範，瞭解向量搜尋技術實際能做到的範例，
並快速上手 Vector Search。

[Vector Search 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart.md.txt)：在
30 分鐘內試用 Vector Search，使用範例資料集建構、部署及查詢
Vector Search 索引。本教學涵蓋設定、資料
準備、索引建立、部署、查詢與清理。

[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/setup.md.txt)：選擇並訓練模型來準備您的嵌入，
並準備您的資料。接著，選擇公開
或私有端點，將查詢索引部署至該端點。

[Vector Search 定價與定價計算工具](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#vector-search)：
Vector Search 定價包含用於託管已部署索引的虛擬機器費用，
以及建構與更新索引的費用。
即使是最小規模的設定（每月不到 100 美元），也能為中等規模的使用案例提供高輸送量。如要估算每月費用：

1. 前往 [Google Cloud 定價計算工具](https://cloud.google.com/products/calculator)。
2. 按一下「Add to estimate」。
3. 搜尋 Gemini Enterprise Agent Platform。
4. 按一下「Gemini Enterprise Agent Platform」按鈕。
5. 從「Service type」下拉式選單中選擇「Gemini Enterprise Agent Platform Vector Search」。
6. 保留預設設定或自行設定。每月預估費用會顯示在「Cost details」面板中。

> [!NOTE]
> **注意：**資料集大小與限制條件（篩選）會影響分片數量。限制條件數量過多會增加記憶體用量，並導致建立更多分片，以分散記憶體負載。

## 文件

### 管理索引與端點

[索引總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#index_overview)

[設定索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#index-metadata-file)

[建立索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#create-index)

[建立索引端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-public.md.txt#create-index-endpoint)

[查詢資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-public-endpoint.md.txt)

### 進階主題

[混合搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt)

### API

[Agent Platform SDK 與用戶端程式庫的比較](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt#sdk-vs-client-library)

[安裝 Gemini Enterprise Agent Platform 用戶端程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries.md.txt)

[Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)

- [Class MatchingEngineIndex](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.MatchingEngineIndex.md.txt)
- [Class MatchingEngineIndexEndpoint](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.MatchingEngineIndexEndpoint.md.txt)

[Python 用戶端](https://docs.cloud.google.com/python/docs/reference.md.txt)

- [Package index_endpoint_service](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.services.index_endpoint_service.md.txt)
- [Package index_service](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.services.index_service.md.txt)
- [Package match_service](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.services.match_service.md.txt)

[Java 用戶端](https://docs.cloud.google.com/java/docs/reference.md.txt)

- [Class IndexServiceClient](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.IndexServiceClient.md.txt)
- [Class IndexEndpointServiceClient](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.IndexEndpointServiceClient.md.txt)
- [Class MatchServiceClient](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.MatchServiceClient.md.txt)

### 更多資源

[Vector Search 配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt#vector-search)

[取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/support.md.txt)

## 使用案例與部落格

向量搜尋技術正成為使用 AI 的企業的核心樞紐。
就像關聯式資料庫在 IT 系統中的作用一樣，它會依據相關性連結文件、內容、產品、使用者、事件等各種
業務元素。除了搜尋文件與圖片等傳統媒體之外，Vector Search 還能支援智慧
推薦、將業務問題與解決方案配對，甚至將 IoT 訊號
連結至監控警示。這是一款多功能的工具，對於因應
日益成長的 AI 企業資料版圖不可或缺。

|---|---|
| <br /> ![Search and information retrieval](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/magnifying-glass-icon.png) **搜尋／資訊擷取** ![Vector Search for Recommendation Systems](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/recommendation-systems-icon.png) **推薦系統** <br /> | <br /> **[How Gemini Enterprise Agent Platform vector search helps unlock high-performance gen AI apps](https://cloud.google.com/blog/products/ai-machine-learning/build-fast-and-scalable-ai-applications-with-vertex-ai)：** Vector Search 支援多種應用，包括電子商務、RAG 系統與推薦引擎，以及聊天機器人、多模態搜尋等。混合搜尋更能提升小眾詞彙的搜尋結果。Bloomreach、eBay 與 Mercado Libre 等客戶使用 Gemini Enterprise Agent Platform，看中的是其效能、擴充性與成本效益，並獲得更快的搜尋速度與更高的轉換率等效益。**[eBay uses Vector Search for recommendations](https://cloud.google.com/blog/products/ai-machine-learning/ebay-uses-vertex-ai-vector-search-for-recommendations)：** 說明 eBay 如何將 Vector Search 用於其推薦系統。這項技術讓 eBay 能在其龐大的型錄中找出相似產品，改善使用者體驗。**[Mercari leverages Google's vector search technology to create a new marketplace](https://cloud.google.com/blog/topics/developers-practitioners/mercari-leverages-googles-vector-search-technology-create-new-marketplace)：** 說明 Mercari 如何使用 Vector Search 改善其新的市集平台。Vector Search 支援該平台的推薦功能，協助使用者更有效率地找到相關產品。**[Gemini Enterprise Agent Platform Embeddings for Text: Grounding LLMs made easy](https://cloud.google.com/blog/products/ai-machine-learning/how-to-use-grounding-for-your-llms-with-text-embeddings)：** 聚焦於使用 Gemini Enterprise Agent Platform Embeddings 為文字資料接地 LLM。Vector Search 在找出相關文字段落方面扮演重要角色，確保模型的回應以事實資訊為依據。**[What is Multimodal Search: "LLMs with vision" change businesses](https://cloud.google.com/blog/products/ai-machine-learning/multimodal-generative-ai-search)：** 探討多模態搜尋，它結合了 LLM 與視覺理解能力。內容說明 Vector Search 如何處理及比較文字與圖片資料，帶來更全面的搜尋體驗。**[Unlock multimodal search at scale: Combine text \& image power with Gemini Enterprise Agent Platform](https://cloud.google.com/blog/products/ai-machine-learning/combine-text-image-power-with-vertex-ai)：** 說明如何使用 Gemini Enterprise Agent Platform 建構多模態搜尋引擎，結合文字與圖片搜尋，並採用加權 Rank-Biased Reciprocal Rank 集成方法。這能改善使用者體驗，並提供更相關的結果。**[Scaling deep retrieval with TensorFlow Recommenders and Vector Search](https://cloud.google.com/blog/products/ai-machine-learning/scaling-deep-retrieval-tensorflow-two-towers-architecture)：** 說明如何使用 TensorFlow Recommenders 與 Vector Search 建構播放清單推薦系統，涵蓋深度擷取模型、訓練、部署與擴充。 <br /> |
| <br /> ![Gen AI in Use](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/gen-ai-icon.png) **Gen AI：為 RAG 與代理程式擷取** <br /> | <br /> **[Gemini Enterprise Agent Platform and Denodo unlock enterprise data with Gen AI](https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-and-denodo-unlock-enterprise-data-with-gen-ai)：** 展示 Gemini Enterprise Agent Platform 與 Denodo 的整合如何讓企業使用生成式 AI 從資料中獲得深入分析。Vector Search 是在企業環境中有效率地存取及分析相關資料的關鍵。**[Infinite Nature and the nature of industries: This 'wild' demo shows the diverse possibilities of AI](https://cloud.google.com/transform/infinite-nature-gen-ai-biodiversity-demo-industry-applications)：** 展示一個示範，說明 AI 在不同產業中的潛力。它運用 Vector Search 支援生成式推薦與多模態語意搜尋。**[Infinite Fleurs: Discover AI-assisted creativity in full bloom](https://cloud.google.com/transform/infinite-fleurs-ai-assisted-creativity-demo-cannes-lions)：** Google 的 Infinite Fleurs 是一項使用 Vector Search 與 Gemini 模型的 AI 實驗，依據使用者提示詞生成獨一無二的花束。這項技術展現了 AI 在各產業激發創意的潛力。**[LlamaIndex for RAG on Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/llamaindex-for-rag-on-google-cloud)：** 說明如何使用 LlamaIndex，搭配大型語言模型促進檢索增強生成 (RAG)。LlamaIndex 運用 Vector Search 從知識庫中擷取相關資訊，產生更準確且符合脈絡的回應。**[RAG and grounding on Gemini Enterprise Agent Platform](https://cloud.google.com/blog/products/ai-machine-learning/rag-and-grounding-on-vertex-ai)：** 探討 Gemini Enterprise Agent Platform 上的 RAG 與接地技術。Vector Search 協助在擷取過程中找出相關的接地資訊，讓生成的內容更準確可靠。**[Vector Search on LangChain](https://python.langchain.com/docs/integrations/vectorstores/google_vertex_ai_vector_search)：** 提供指南，說明如何將 Vector Search 與 LangChain 搭配使用，為文字資料建構及部署向量資料庫索引，包括問答與 PDF 處理。 <br /> |
| ![Computer Data Analytics Icon](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/computer-icon.png) **BI、資料分析、監控等** <br /> | <br /> **[Enabling real-time AI with Streaming Ingestion in Agent Platform](https://cloud.google.com/blog/products/ai-machine-learning/real-time-ai-with-google-cloud-vertex-ai/)：** 探討 Vector Search 中的串流更新，以及它如何提供即時 AI 功能。這項技術可即時處理及分析傳入的資料串流。 <br /> |

## 相關資源

您可以使用下列資源開始使用 Vector Search：

- [筆記本與解決方案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt#notebooks-solutions)
- [教學與訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt#training)
- [相關產品](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt#related-products)
- [深入探討素材](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt#deep-dive-resources)

### 筆記本與解決方案

<br />

<br />

|---|---|
| [![Agent Platform Vector Search Quickstart](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/run-a-query-preview.png)](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/vector-search-quickstart.ipynb) | [![Getting Started with Text Embeddings and Vector Search](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/ann-conceptual-diagram.png)](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/intro-textemb-vectorsearch.ipynb) |
| **[Agent Platform Vector Search Quickstart](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/vector-search-quickstart.ipynb)：** 提供 Vector Search 的總覽。專為剛接觸這個平台、想快速上手的使用者設計。 | **[Getting Started with Text Embeddings and Vector Search](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/intro-textemb-vectorsearch.ipynb)：** 介紹文字嵌入與向量搜尋。說明這些技術的運作方式，以及如何運用它們改善搜尋結果。 |
| [![A Hybrid Search Tutorial with Vector Search](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/sparse-embeddings-conceptual-example.png)](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/hybrid-search.ipynb) | [![Gemini RAG Engine with Vector Search](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/vector-search-rag-engine-preview.png)](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_vector_search.ipynb) |
| **[Combining Semantic \& Keyword Search: A Hybrid Search Tutorial with Gemini Enterprise Agent Platform Vector Search](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/hybrid-search.ipynb)：** 提供如何使用 Vector Search 進行混合搜尋的說明。涵蓋設定及設定混合搜尋系統的步驟。 | **[RAG Engine on Gemini Enterprise Agent Platform with Vector Search](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/rag_engine_vector_search.ipynb)：** 探討 RAG Engine 與 Vector Search 的搭配使用。討論結合這兩項技術的好處，並提供在實際應用中如何運用它們的範例。 |
| [![Infrastructure for a RAG-capable generative AI application using Agent Platform and Vector Search](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/infrastructure-architecture.png)](https://cloud.google.com/architecture/gen-ai-rag-vertex-ai-vector-search) | [![The Google Cloud architecture](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/google-cloud-architecture.png)](https://cloud.google.com/architecture/implement-two-tower-retrieval-large-scale-candidate-generation) |
| **[Infrastructure for a RAG-capable generative AI application using Gemini Enterprise Agent Platform and Vector Search](https://cloud.google.com/architecture/gen-ai-rag-vertex-ai-vector-search)：** 詳細說明使用 Vector Search、Cloud Run 與 Cloud Storage 建構生成式 AI 應用程式與 RAG 的架構，涵蓋使用案例、設計選擇與關鍵考量。 | **[Implement two-tower retrieval for large-scale candidate generation](https://cloud.google.com/architecture/implement-two-tower-retrieval-large-scale-candidate-generation)：** 提供參考架構，說明如何使用 Gemini Enterprise Agent Platform 實現端對端的雙塔候選生成工作流程。雙塔建模框架是強大的擷取技術，適用於個人化使用案例，因為它能學習兩個不同實體（例如網路查詢與候選項目）之間的語意相似度。 |

### 訓練

[**Getting Started with Vector Search and Embeddings**](https://www.cloudskillsboost.google/focuses/81832?catalog_rank=%7B%22rank%22:1,%22num_filters%22:0,%22has_search%22:true%7D&parent=catalog&search_id=39820664)
Vector Search 用於找出相似或相關的項目。它可用於
推薦、搜尋、聊天機器人與文字分類。流程
包括建立嵌入、將嵌入上傳至 Google Cloud，以及為查詢建立索引。這個實驗室聚焦於使用 Gemini Enterprise Agent Platform 的文字嵌入，不過
也可以為其他資料類型生成嵌入。

[**Vector Search and Embeddings**](https://www.cloudskillsboost.google/course_templates/939?catalog_rank=%7B%22rank%22:2,%22num_filters%22:0,%22has_search%22:true%7D&search_id=39820664)
本課程介紹 Vector Search，並說明如何
使用它搭配用於嵌入的大型語言模型 (LLM) API，建構搜尋應用程式。本課程包含 Vector Search
與文字嵌入的概念課程、在 Gemini Enterprise Agent Platform 上建構 Vector Search
的實作示範，以及實作實驗室。

[**Understanding and Applying Text Embeddings**](https://www.deeplearning.ai/short-courses/google-cloud-vertex-ai/)
Gemini Enterprise Agent Platform Embeddings API 會生成文字嵌入，也就是

文字的數值表示法，用於識別相似項目等工作。

在本課程中，您將使用文字嵌入執行分類與
語意搜尋等工作，並結合語意搜尋與 LLM，使用 Gemini Enterprise Agent Platform 建構問答
系統。

[**Machine Learning Crash Course: Embeddings**](https://developers.google.com/machine-learning/crash-course/embeddings)
本課程介紹詞嵌入，並將其與稀疏表示法對比。
內容探討取得嵌入的方法，並區分靜態
嵌入與脈絡嵌入。

### 相關產品

[**Gemini Enterprise Agent Platform Embeddings**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings.md.txt)
提供 Embeddings API 的總覽。文字與多模態嵌入的使用案例，
以及其他資源與相關 Google Cloud 服務的連結。

[**Agent Search on Gemini Enterprise Agent Platform ranking API**](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking.md.txt)
ranking API 使用預先訓練的
語言模型，依據文件與查詢的相關性重新排序文件，並提供精確的分數。它非常適合改善來自包括 Vector Search 在內各種來源的搜尋結果。

[**Feature Store on Gemini Enterprise Agent Platform**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore.md.txt)
讓您使用 BigQuery 作為資料來源，管理及提供特徵資料。
它會佈建用於線上服務的資源，充當中繼資料層，直接從 BigQuery 提供
最新的特徵值。Agent Platform Feature Store 可
即時擷取 Vector Store 為查詢傳回之項目的特徵值。

[**Agent Platform Pipelines**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)
Agent Platform Pipelines 讓您能以無伺服器方式，透過 ML 管道協調 ML 工作流程，實現 ML 系統的自動化、監控與治理。您可以批次執行使用 Kubeflow Pipelines 或
TensorFlow Extended (TFX) 架構定義的 ML 管道。Pipelines 可
建構自動化管道來生成嵌入、建立及更新
Vector Search 索引，並為正式環境的搜尋
與推薦系統形成 MLOps 設定。

### 深入探討資源

[**Enhancing your gen AI use case with Gemini Enterprise Agent Platform embeddings and task types**](https://cloud.google.com/blog/products/ai-machine-learning/improve-gen-ai-search-with-vertex-ai-embeddings-and-task-types)
聚焦於使用 Gemini Enterprise Agent Platform Embeddings
與工作類型改善生成式 AI 應用程式。Vector Search 可搭配工作類型嵌入使用，
透過找出更相關的
資訊，強化生成內容的脈絡與準確度。

[**TensorFlow Recommenders**](https://www.tensorflow.org/recommenders)
用於建構推薦系統的開放原始碼程式庫。它簡化了
從資料準備到部署的流程，並支援彈性的模型建構。
TFRS 提供教學與資源，能建立精密的
推薦模型。

[**TensorFlow Ranking**](https://www.tensorflow.org/ranking)
TensorFlow Ranking 是開放原始碼程式庫，用於建構可擴充的
神經網路學習排序 (LTR) 模型。它支援各種損失函數與
排名指標，應用於搜尋、推薦等領域。
這個程式庫由 Google AI 積極開發中。

[**Announcing ScaNN: Efficient Vector Similarity Search**](https://research.google/blog/announcing-scann-efficient-vector-similarity-search/)
Google 的 ScaNN 是一種高效率向量相似度搜尋演算法，運用
新穎的技術，提升找出最近鄰的準確度與速度。
它優於現有方法，在需要語意搜尋的機器學習
工作中應用廣泛。Google 的研究範圍涵蓋各個領域，
包括基礎 ML 與 AI 對社會的影響。

[**SOAR: New algorithms for even faster Vector Search with ScaNN**](https://research.google/blog/soar-new-algorithms-for-even-faster-vector-search-with-scann/)
Google 的 SOAR 演算法透過引入
受控的冗餘，提升了 Vector Search 的效率，讓搜尋更快、索引更小。SOAR 會將
向量指派至多個叢集，建立「備援」搜尋路徑，以改善效能。

## 相關影片

<br />

[影片](https://www.youtube.com/watch?v=Y5Jm_Gtfhsg)   

<br />

[**Get Started with Vector Search using Agent Platform**](https://www.youtube.com/watch?v=Y5Jm_Gtfhsg)

Vector Search 是建構 AI 應用程式的強大工具。
這部影片介紹這項技術，並提供逐步
開始使用的指南。

*** ** * ** ***

<br />

[影片](https://www.youtube.com/watch?v=mLY2e4n0lKE)   

<br />

[**Learn Hybrid Search with Vector Search**](https://www.youtube.com/watch?v=mLY2e4n0lKE)

Vector Search 可用於混合搜尋，讓您結合
向量搜尋的威力與傳統
搜尋引擎的彈性與速度。這部影片介紹混合搜尋，並說明如何使用
Vector Search 進行混合搜尋。

*** ** * ** ***

<br />

[影片](https://www.youtube.com/watch?v=_6qSVLuLRY4)   

<br />

[**You're Already Using Vector Search! Here's How to Be an Expert**](https://www.youtube.com/watch?v=_6qSVLuLRY4)

您知道嗎？您可能每天都在不知不覺中使用向量搜尋。
從在社群媒體上找到那個難以尋覓的產品，到追蹤腦海中揮之不去的歌曲，
向量搜尋正是這些日常體驗背後的 AI 魔力。

*** ** * ** ***

<br />

[影片](https://www.youtube.com/watch?v=BgfSCTdlvAA)   

<br />

[**New "task type" embedding from the DeepMind team improves RAG search quality**](https://www.youtube.com/watch?v=BgfSCTdlvAA)

使用 Google DeepMind 團隊開發的新型 *task type*
嵌入，改善 RAG 系統的準確度與相關性。跟著影片瞭解
RAG 搜尋品質的常見挑戰，以及工作類型嵌入如何
有效彌合問題與答案之間的語意落差，帶來
更有效的擷取與更佳的 RAG 效能。

## Vector Search 術語

這份清單包含一些您需要瞭解的重要術語，才能
使用 Vector Search：

- **Vector**：向量是具有大小與方向的浮點值清單。
  它可用於表示任何類型的資料，例如數字、空間中的點，
  以及方向。

- **Embedding**：嵌入是一種向量，用於以捕捉資料語意的方式表示
  資料。嵌入通常
  使用機器學習技術建立，常用於自然
  語言處理 (NLP) 與其他機器學習應用。

  - **Dense embeddings**：稠密嵌入表示文字的語意，
    使用大多包含非零值的陣列。透過稠密
    嵌入，可依據語意
    相似度傳回相似的搜尋結果。

  - **Sparse embeddings**：稀疏嵌入表示文字語法，
    使用高維度陣列，其中非零值相較於稠密嵌入非常少。稀疏嵌入常用於關鍵字搜尋。

- **Hybrid search**：混合搜尋同時使用稠密與稀疏嵌入，
  讓您能依據關鍵字搜尋與
  語意搜尋的組合進行搜尋。Vector Search 支援依據稠密
  嵌入、稀疏嵌入與混合搜尋進行搜尋。

- **Index**：索引是為了相似度搜尋而一起部署的向量集合。
  可以將向量新增至索引，或從索引中移除。相似度搜尋
  查詢會發送至特定索引，並搜尋該索引中的向量。

- **Ground truth**：這個術語是指對照真實世界驗證機器
  學習的準確度，例如 ground truth 資料集。

- **Recall**：召回率是指索引傳回的最近鄰中，實際為真正最近鄰的百分比。例如，若針對 20 個最近鄰的最近鄰查詢傳回了 19 個 ground truth 最近鄰，
  召回率為 19/20x100 = 95%。

- **Restrict**：限制功能會使用布林規則，將搜尋限制在索引的子集合內。Restrict 也稱為「篩選」。透過
  Vector Search，您可以使用數字篩選與文字屬性
  篩選。
