---
title: "向量資料庫選項"
original_title: "Vector DB Choices"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/vector-db-choices"
lastmod: "2026-11-20T00:25:38+00:00"
---

[VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)與
CMEK 皆受 Gemini Enterprise Agent Platform 上的 RAG Engine 支援。資料落地（data residency）與 AXT 安全控制則不
支援。
由 RAG Engine 管理的 Spanner 執行個體
會用作向量資料庫，且已正式推出（GA）並啟用計費。如需詳細資訊，請參閱 [RAG Engine on Gemini Enterprise Agent Platform
計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing)。

本頁介紹 RAG Engine 支援的向量資料庫。
您也可以了解如何將向量資料庫（向量儲存庫）連接到您的 RAG
語料庫。

向量資料庫在為 RAG 應用程式實現檢索方面扮演關鍵角色。
向量資料庫提供一種專門的方式來儲存與查詢向量嵌入（vector embeddings），
向量嵌入是文字或其他資料的數學表示形式，能捕捉
語意意涵與關聯性。向量嵌入讓 RAG 系統能
在龐大的知識庫中快速且準確地找到最相關的資訊，
即使面對複雜或細微的查詢也不例外。結合
嵌入模型後，向量資料庫能協助克服 LLM 的
限制，並提供更準確、更相關且更完整的回應。

## 支援的向量資料庫

建立 RAG 語料庫時，RAG Engine 提供
企業級的 `RagManagedDb` 作為預設向量資料庫，無需
額外佈建或管理。`RagManagedDb` 同時提供 KNN 與 ANN
搜尋選項，並可切換至基本層級，方便快速進行原型開發
與實驗。如需進一步了解如何在 `RagManagedDb` 上選擇檢索策略
或更新層級，請參閱[在 RAG 中使用 `RagManagedDb`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag)。如需讓 RAG Engine
自動為您建立與管理向量資料庫，請參閱 [REST 資源：
projects.locations.ragCorpora](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora)。

除了預設的 `RagManagedDb` 之外，RAG Engine
也讓您能在 RAG 語料庫中佈建並使用您自己的向量資料庫。在這種
情況下，您需自行負責向量資料庫的生命週期與可擴展性。

## 向量資料庫選項比較

下表列出 RAG Engine 支援的向量資料庫選項，
並提供說明如何在 RAG 語料庫中使用這些向量資料庫的頁面連結。

| 向量資料庫 | 優點 | 最適用於 | 缺點 | 支援的距離指標 | 搜尋類型 | 推出階段 |
|---|---|---|---|---|---|---|
| [`RagManagedDb`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag.md.txt)（預設）是一種區域分散式的可擴展資料庫服務，提供極高的一致性與高可用性，可用於向量搜尋。easy simple fast quick | - 無需設定。 - 適用於企業規模與小規模使用案例。 - 極高的一致性。 - 高可用性。 - 低延遲。 - 非常適合交易型工作負載。 - 已啟用 CMEK。 | - 產生大量文件。 - 建構企業規模的 RAG。 - 開發快速概念驗證。 - 提供低廉的佈建與維護成本。 - 搭配聊天機器人使用。 - 建構 RAG 應用程式。 | - 為達到最佳召回率，ANN 功能要求在資料發生重大變更後重建索引。 | `cosine` | KNN（預設）與 ANN | 正式推出 |
| [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-vertexai-vector-search.md.txt) 是 Agent Platform 內針對機器學習工作最佳化的向量資料庫服務。 | - 與其他 Google Cloud 服務整合。 - 可擴展性與可靠性由 Google Cloud 基礎架構支援。 - 採用依用量付費的定價方式。 | - 產生大量文件。 - 建構企業規模的 RAG。 - 管理向量資料庫基礎架構。 - 既有的 Google Cloud 客戶，或想使用多項 Google Cloud 服務的任何人。 | - 更新不會立即反映。 - 與 Google Cloud 供應商綁定。 - 依使用案例而定，費用可能較高。 | `cosine` `dot-product` | ANN | 正式推出 |
| [Gemini Enterprise Agent Platform 上的 Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-feature-store-with-rag.md.txt) 是一項用於組織、儲存與提供機器學習特徵的代管服務。 | - 與 Gemini Enterprise Agent Platform 及其他 Google Cloud 服務整合。 - 可擴展性與可靠性由 Google Cloud 基礎架構支援。 - 利用既有的 BigQuery 基礎架構。 | - 產生大量文件。 - 建構企業規模的 RAG。 - 管理向量資料庫基礎架構。 - 既有的 Google Cloud 客戶，或想使用多項 Google Cloud 服務的客戶。 | - 變更需在手動同步後，才會出現在線上商店中。 - 與 Google Cloud 供應商綁定。 | `cosine` `dot-product` `L2 squared` | ANN | 預覽 |
| [Weaviate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-weaviate-db.md.txt) 是一種靈活且模組化的開源向量資料庫。 | - 支援多種資料類型，並提供內建的圖形功能。 - 提供開源版本與活躍的社群。 - 高度靈活且可自訂。 - 支援多樣化的資料類型與不同模態（如文字與圖片）的模組。 - 可在 Google Cloud、AWS 與 Azure 等雲端供應商之間選擇。 | - 產生大量文件。 - 建構企業規模的 RAG。 - 管理向量資料庫基礎架構。 - 既有的 Weaviate 客戶。 | - 更新不會立即反映。 - 設定與管理可能較為複雜。 - 效能會依設定而有所不同。 | `cosine` `dot-product` `L2 squared` `hamming` `manhattan` | ANN + 混合搜尋支援 | 預覽 |
| [Pinecone](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-pinecone.md.txt) 是一種完全代管的雲端原生向量資料庫，專為高效能相似度搜尋而設計。 | - 可快速上手。 - 卓越的可擴展性與效能。 - 專注於向量搜尋，並具備篩選與中繼資料搜尋等進階功能。 - 可在 Google Cloud、AWS 與 Azure 等雲端供應商之間選擇。 | - 產生大量文件。 - 建構企業規模的 RAG。 - 管理向量資料庫基礎架構。 - 既有的 Pinecone 客戶。 | - 更新不會立即反映。 - 可能比其他選項更昂貴。 - 配額與限制會制約規模與效能。 - 對底層基礎架構的控制有限。 | `cosine` `euclidean` `dot-product` | ANN | 正式推出 |

## 後續步驟

- 如需建立 RAG 語料庫，請參閱[方法：ragCorpora.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/create.md.txt)

- 如需列出 RAG 語料庫，請參閱[方法：ragCorpora.list](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/list.md.txt)
