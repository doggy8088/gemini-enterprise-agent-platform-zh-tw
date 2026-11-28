---
title: "瞭解 RagManagedDb"
original_title: "Understanding RagManagedDb"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/understanding-ragmanageddb"
lastmod: "2026-09-16T20:34:52+00:00"
---

Agent Platform RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls) 與
CMEK，但不支援資料駐留與 AXT 安全控制。

本頁向您介紹 `RagManagedDb`、其底層技術，以及
`RagManagedDb` 在 Gemini Enterprise Agent Platform 上的 RAG Engine 中如何使用。此外，本頁
說明可用於調整效能的不同層級（這可能會影響您的費用），並提供刪除
RAG Engine 資料的指示，刪除後即停止計費。

> [!IMPORTANT]
> **Important:** `RagManagedDb` 預設即會使用，並採用 Spanner。客戶將依使用 Google 代管的 Spanner 執行個體付費；該執行個體佈建於 Google 租用戶專案中，採用標準 Spanner SKU。

## 總覽

Gemini Enterprise Agent Platform 上的 RAG Engine 使用 `RagManagedDb`，這是一個企業級、
全代管的 Google Spanner 執行個體，由 RAG Engine 用於資源儲存，
也可選擇作為您 RAG 語料庫的
[首選向量資料庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag)。

透過 Spanner，RAG Engine 提供
一致、高可用且高度可擴充的資料庫，以支援您的
應用程式。如需進一步瞭解 Google Spanner，請參閱
[Spanner](https://docs.cloud.google.com/spanner)。

無論您選擇何種向量資料庫，RAG Engine 都會將您的 RAG 語料庫與 RAG 檔案資源
中繼資料儲存在 `RagManagedDb` 中。向量
資料庫僅用於嵌入的儲存與擷取。除了
資源儲存之外，`RagManagedDb` 也可用於儲存與管理您文件的向量
表示。向量資料庫接著會根據文件與給定查詢的語意相似度，擷取
相關文件。

## 管理層級

Gemini Enterprise Agent Platform 上的 RAG Engine 可讓您根據
使用量與效能需求，透過兩種層級的選擇來擴充 `RagManagedDb` 執行個體，
也可以選擇使用
第三種層級刪除您的 RAG Engine 資料。

層級是專案層級的設定，可在 `RagEngineConfig`
資源中取得，會影響使用 `RagManagedDb` 的 RAG 語料庫。`RagEngineConfig` 中提供下列
層級：

- **Scaled tier**：此層級提供生產規模的效能以及
  自動擴充功能。適合擁有大量
  資料或效能敏感工作負載的客戶。在內部，此層級會將
  Spanner 執行個體設定為自動擴充設定，最少
  1 個節點（1,000 個處理單元），最多 10 個節點（10,000
  個處理單元）。

- **Basic tier (default)**：此層級提供具成本效益且運算量低的
  層級，可能適合下列部分情況：

  - 試用 `RagManagedDb`。
  - 資料量小。
  - 對延遲不敏感的工作負載。
  - 僅將 RAG Engine 與其他向量資料庫搭配使用。

  為提供 Basic 層級，`RagManagedDb` 會將底層
  Spanner 執行個體設定為固定的 100 個處理
  單元，相當於 0.1 個節點。
- **Unprovisioned tier**：此層級會刪除 `RagManagedDb` 及其
  底層 Spanner 執行個體。Unprovisioned 層級會停用
  RAG Engine 服務，並刪除您在此
  服務中保存的資料，無論您的
  `RagCorpora` 使用何種向量資料庫。這將停止該服務的計費。如需更多計費資訊，請參閱 \[RAG Engine on Gemini Enterprise Agent Platform
  billing\]rag-engine-billing)。

  資料刪除後即無法復原。若要再次開始使用 RAG Engine，您必須呼叫 `UpdateRagEngineConfig` API 來更新層級。

> [!NOTE]
> **Note:** `v1beta1` 版本的 Enterprise 層級已更名為 Scaled 層級。

## 取得專案設定

下列程式碼範例示範如何針對每種層級使用 `GetRagEngineConfig` API：

- [Version 1
  (v1)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/getRagEngineConfig) API
  程式碼範例。

- [v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/getRagEngineConfig) API
  程式碼範例。

## 更新專案設定

下列程式碼範例示範如何針對每種層級使用 `UpdateRagEngineConfig`
API：

- [Version 1
  (v1)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/updateRagEngineConfig)
  API 程式碼範例。

- [v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/updateRagEngineConfig)
  API 程式碼範例。

## 後續步驟

- 如需瞭解如何使用預設的 RAG API v1，請參閱 [RAG API
  v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora)。

- 如需瞭解如何使用 RAG API v1beta1，請參閱 [RAG API
  v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora)。

- 如需進一步瞭解 `RagManagedDb`，以及如何管理您的層級設定
  與 RAG 語料庫層級的擷取策略，請參閱 [將 RagManagedDb 與
  Gemini Enterprise Agent Platform 上的 RAG Engine 搭配使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag)。
