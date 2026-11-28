---
title: "RAG Engine 總覽"
original_title: "RAG Engine Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK。不支援資料落地（data residency）與 AXT 安全控制。

如果您在已正式推出（GA）的位置使用 RAG Engine 託管的 Spanner
執行個體作為向量資料庫，Google Cloud
會向您收取該 Spanner 執行個體的費用。詳情請參閱
[Gemini Enterprise Agent Platform 上 RAG Engine 的計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing.md.txt)。

您必須加入許可清單，才能在
`us-central1`、
`us-east1`、`us-east4` 與
`europe-west1` 存取
RAG Engine。既有專案的使用者
不受影響；新專案的使用者可以試用其他區域。

本頁說明 RAG Engine 是什麼，以及它
如何運作。

| **說明** | **控制台** |
|---|---|
| 如要瞭解如何使用 Vertex AI SDK 執行 Gemini Enterprise Agent Platform 上的 RAG Engine 工作，請參閱 [Python 版 RAG 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart.md.txt)。 | [試用 RAG Engine](https://console.cloud.google.com/agent-platform/rag) |

## 總覽

RAG Engine 是 Gemini Enterprise Agent Platform 的一個元件，
支援檢索增強生成（Retrieval-Augmented Generation，RAG）。
RAG Engine 也是一套資料框架，用於開發
具備脈絡增強能力的大型語言模型（LLM）應用程式。所謂脈絡增強，
是指將 LLM 應用在您的資料上，這正是檢索增強
生成（RAG）的實作方式。

LLM 常見的一個問題是它們不理解私有知識，也就是
您組織的資料。透過 RAG Engine，您可以
以額外的私有資訊豐富 LLM 的脈絡，讓模型
減少幻覺，並更準確地回答問題。

將額外的知識來源與 LLM 既有的知識
結合起來，就能提供更好的脈絡。改善後的脈絡加上查詢，
能提升 LLM 回應的品質。

下圖說明理解
RAG Engine 的關鍵概念。

![Agent Platform RAG 關鍵
概念](https://docs.cloud.google.com/static/vertex-ai/images/Vertex-RAG-Diagram.png)

這些概念依檢索增強生成
（RAG）流程的順序列出。

1. **資料擷取（Data ingestion）**：從不同資料來源擷取資料，例如
   本機檔案、Cloud Storage 與 Google Drive。

2. [**資料轉換**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/fine-tune-rag-transformations.md.txt)：
   轉換資料，為建立索引做準備。例如，將資料
   切分為區塊（chunk）。

3. [**Embedding**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)：
   以數字表示單字或文字片段。這些數字捕捉了
   文字的語意與脈絡。相似或相關的單字或
   文字，其 embedding 往往也相近，也就是在
   高維向量空間中距離更接近。

4. **資料索引（Data indexing）**：RAG Engine 會建立一個稱為
   [語料庫（corpus）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus.md.txt#corpus-management) 的索引。這個
   索引會組織知識庫的結構，使其針對搜尋最佳化。例如，
   這個索引就像一本龐大參考書的詳細目錄。

5. **擷取（Retrieval）**：當使用者提出問題或提供提示詞時，RAG Engine 中的擷取
   元件會搜尋其知識
   庫，找出與查詢相關的資訊。

6. **生成（Generation）**：擷取到的資訊會成為加入
   原始使用者查詢的脈絡，引導生成式 AI 模型生成基於事實、
   [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 且
   相關的回應。

## 支援的區域

RAG Engine 支援下列區域：

| 區域 | 位置 | 說明 | 推出階段 |
|---|---|---|---|
| `us-central1` | Iowa | 支援 `v1` 與 `v1beta1` 版本。 | 許可清單、GA |
| `us-east4` | Virginia | 支援 `v1` 與 `v1beta1` 版本。 | 許可清單、GA |
| `us-east1` | Moncks Corner, SC | 支援 `v1` 與 `v1beta1` 版本。 | 許可清單、預覽 |
| `europe-west3` | Frankfurt, Germany | 支援 `v1` 與 `v1beta1` 版本。 | GA |
| `europe-west4` | Eemshaven, Netherlands | 支援 `v1` 與 `v1beta1` 版本。 | GA |
| `asia-east1` | Taiwan | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `asia-northeast1` | Tokyo | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `asia-northeast3` | Seoul | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `asia-south1` | Mumbai | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `asia-southeast1` | Singapore | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `europe-central2` | Warsaw | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `europe-north1` | Finland | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `europe-southwest1` | Madrid | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `europe-west1` | Belgium | 支援 `v1` 與 `v1beta1` 版本。 | 許可清單、預覽 |
| `europe-west2` | London | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `europe-west6` | Zürich | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `europe-west8` | Milan | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `europe-west9` | Paris | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `us-east5` | Columbus, OH | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `us-south1` | Dallas, TX | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `us-west1` | Oregon | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |
| `us-west4` | Las Vegas, NV | 支援 `v1` 與 `v1beta1` 版本。 | 預覽 |

- `us-central1`、`us-east1`、`us-east4` 與 `europe-west1` 已改為 `Allowlist`。如果您想試用 RAG Engine，請試用其他區域。

## 刪除 RAG Engine

如要進一步瞭解如何刪除 RAG Engine，請參閱
下列參考文件：

- 第 1 版（v1）API
  [參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/updateRagEngineConfig.md.txt)

- v1beta1 API
  [參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/updateRagEngineConfig.md.txt)

## 後續步驟

- 如要瞭解如何使用 Vertex AI SDK 執行
  Gemini Enterprise Agent Platform 上的 RAG Engine 工作，請參閱 [Python 版 RAG 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart)。

- 如要瞭解接地，請參閱[接地
  總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview)。

- 如要進一步瞭解 RAG 的回應，請參閱
  [`GenerateContentResponse`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt)。
