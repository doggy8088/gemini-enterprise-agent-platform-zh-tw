---
title: "RAG Engine 計費"
original_title: "RAG Engine Billing"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK。不支援資料落地（data residency）與 AXT 安全控制。

本頁說明 Gemini Enterprise Agent Platform 上 RAG Engine 的定價與計費方式，計費依據是您使用的
RAG Engine 元件，例如模型、
重新排序（reranking）與向量儲存。

詳情請參閱 [Gemini Enterprise Agent Platform 上的 RAG Engine
總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) 頁面。

## 定價與計費

下表說明使用 RAG 元件時的計費方式。

| **元件** | **RAG Engine 的計費方式** |
|---|---|
| [資料擷取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-data-ingestion.md.txt) | RAG Engine 支援從不同資料來源擷取資料，例如上傳本機檔案、Cloud Storage 與 Google Drive。從 RAG Engine 存取這些資料來源中的檔案是免費的，但這些資料來源可能會收取資料傳輸費用，例如資料輸出（egress）費用。 |
| [資料轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/fine-tune-rag-transformations.md.txt)（檔案解析） | - **預設解析器**：免費。 - **[LLM 解析器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/llm-parser.md.txt)**：RAG Engine 使用您指定的 LLM 模型來解析檔案，LLM 模型費用會直接顯示在您的專案中並由您支付。 - **[Document AI 版面解析器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/layout-parser-integration.md.txt)**：RAG Engine 使用您指定的 Document AI 版面解析器來處理檔案，Document AI 版面解析器的使用費用會直接顯示在您的專案中並由您支付。 |
| [資料轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/fine-tune-rag-transformations.md.txt)（檔案分塊） | 支援固定大小分塊，免費。 |
| [Embedding 生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models.md.txt) | RAG Engine 使用您指定的 embedding 模型來協調 embedding 的生成，您的專案將依該模型支付相關費用。定價詳情請參閱[在 Gemini Enterprise Agent Platform 中建構與部署 AI 模型的費用](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。 |
| 資料索引與擷取 | > [!NOTE] > **注意：** Gemini Enterprise Agent Platform 上的 RAG Engine 使用 Spanner 作為後端，執行資料索引與擷取操作。使用 Spanner 會產生相關計費費用。詳情請參閱 [Spanner 定價](https://docs.cloud.google.com/spanner/pricing)。 RAG Engine 支援兩類用於向量搜尋的向量資料庫： - RAG 託管資料庫 - 自備（Bring-Your-Own）向量資料庫 RAG 託管資料庫有兩個用途： - RAG 託管資料庫儲存 RAG 資源，例如 RAG 語料庫與 RAG 檔案，不含檔案內容。 - 依您的選擇，負責向量搜尋的 embedding 索引與擷取。 RAG 託管資料庫使用 Spanner 執行個體作為後端。RAG Engine 會為您的每個專案佈建一個客戶專屬的 Google Cloud 專案，並管理儲存在 RAG Engine 中的 RAG 託管資源，讓您的資料在實體上相互隔離。如果您選擇 `RagManagedDB` 的 Basic 層級或 Scaled 層級，RAG Engine 會在對應專案中佈建一個 Spanner Enterprise 版執行個體： - **Basic 層級**：100 個處理單元，含備份 - **Scaled 層級**：從 1 個節點（1,000 個處理單元）起跳，自動擴展至最多 10 個節點，含備份 如果您專案中有任何 RAG 語料庫選擇使用 RAG 託管資料庫進行向量搜尋，您將需要支付 RAG 託管 Spanner 執行個體的費用。RAG Engine 會將對應 RAG 託管專案的 Spanner 費用呈現在您的 Google Cloud 專案中，讓您查看並支付 Spanner 執行個體費用。Spanner 的定價詳情請參閱 [Spanner 定價](https://docs.cloud.google.com/spanner/pricing)。 |
| [Gemini Enterprise Agent Platform 上 RAG Engine 的重新排序](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking.md.txt) | 擷取後支援下列排序工具： - **LLM Reranker**：RAG Engine 使用您指定的 LLM 模型重新排序擷取結果，LLM 模型費用會直接顯示在您的專案中並由您支付。 - **Gemini Enterprise Agent Platform 上的 Agent Search 排序 API** ：RAG Engine 使用 Agent Search 排序 API 重新排序擷取結果，[Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/pricing#ranking_api_pricing) 的費用會直接顯示在您的專案中並由您支付。 |

## 刪除 RAG Engine

下列程式碼範例示範如何刪除
RAG Engine，分別適用於 Google Cloud 控制台、Python 與 REST：

- 第 1 版（v1）API
  [參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/updateRagEngineConfig.md.txt)
  與[程式碼
  範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/updateRagEngineConfig)。

- v1beta1 API
  [參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/updateRagEngineConfig.md.txt)
  與[程式碼
  範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/updateRagEngineConfig)。

## 後續步驟

- 如要瞭解如何使用 Vertex AI SDK 執行
  Gemini Enterprise Agent Platform 上的 RAG Engine 工作，請參閱 [Python 版 RAG 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart)。

- 如要瞭解接地，請參閱[接地
  總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview)。

- 如要進一步瞭解 RAG 的回應，請參閱 [RAG Engine 的擷取與生成
  輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-output-explained)。

- 如要瞭解 RAG 架構：

  - [使用
    Agent Platform 與
    Vector Search 打造具備 RAG 能力的生成式 AI 應用程式基礎架構](https://docs.cloud.google.com/architecture/gen-ai-rag-vertex-ai-vector-search)

  - [使用
    Agent Platform 與
    AlloyDB for PostgreSQL 打造具備 RAG 能力的生成式 AI 應用程式基礎架構](https://docs.cloud.google.com/architecture/rag-capable-gen-ai-app-using-vertex-ai)。
