---
title: "Spanner 模式"
original_title: "Spanner mode"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/spanner-mode"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
> **Preview**
>
> Some of the RAG features are Preview offerings, subject to the "Pre-GA Offerings Terms"
> of the [Google Cloud Service Specific
> Terms](https://cloud.google.com/terms/service-terms). Pre-GA products and features are available "as-is" and may have limited support, and
> changes to Pre-GA products and features may not be compatible with other Pre-GA versions. For
> more information, see the [launch stage descriptions](https://cloud.google.com/products#product-launch-stages).
>
> By using the Gemini API on Gemini Enterprise Agent Platform, you agree to the Generative AI Preview
> [terms and conditions](https://cloud.google.com/trustedtester/aitos)(Preview
> Terms).
>
> <br />
>
Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK，但不支援資料落地（data residency）與 AXT 安全控制。

在 Spanner 部署模式中，RAG Engine 使用 `RagManagedDb`，這是一個企業級、全代管的 Google Cloud Spanner 執行個體，供 Gemini Enterprise Agent Platform 上的 RAG Engine 用於儲存資源。您可以視需要將它作為 RAG 語料庫的向量資料庫。

透過 Spanner，RAG Engine 提供一致、高可用性且高度可擴充的專用資料庫，以支援您的應用程式。如需進一步瞭解 Google Cloud Spanner，請參閱 [Spanner](https://cloud.google.com/spanner)。

## 資料儲存與向量搜尋

無論您選擇哪種向量資料庫，RAG Engine 都會將您的 RAG 語料庫與 RAG 檔案資源中繼資料儲存在 `RagManagedDb` 中。向量資料庫僅用於儲存與擷取嵌入（embeddings）。除了儲存資源之外，`RagManagedDb` 也可用於儲存與管理文件的向量表示。接著，向量資料庫會根據文件與指定查詢之間的語意相似度，擷取相關文件。

## 可用層級

RAG Engine 讓您可依使用量與效能需求，透過兩種層級來擴充 `RagManagedDb` 執行個體。您也可以使用第三種層級來刪除您的 RAG Engine 資料。

層級是專案層級的設定，可在 `RagEngineConfig` 資源中使用，會影響使用 `RagManagedDb` 的 RAG 語料庫。`RagEngineConfig` 提供下列層級：

- **Scaled 層級：** 此層級提供生產規模的效能，並具備自動擴充功能。它適合擁有大量資料或對效能敏感的工作負載的客戶。在內部，此層級會將 Spanner 執行個體設定為自動擴充組態，最少 1 個節點（1,000 個處理單位），最多 10 個節點（10,000 個處理單位）。

- **Basic 層級（預設）：** 此層級提供經濟實惠且運算量低的選項，可能適合下列部分情境：

  - 嘗試使用 `RagManagedDb`
  - 資料量較小
  - 對延遲不敏感的工作負載
  - 僅搭配其他向量資料庫使用 RAG Engine

為了提供 Basic 層級，`RagManagedDb` 會將底層 Spanner 執行個體設定為固定組態，共 100 個處理單位，相當於 0.1 個節點。

- **Unprovisioned 層級：** 此層級會刪除 `RagManagedDb` 及其底層 Spanner 執行個體。Unprovisioned 層級會停用 RAG Engine 服務，並刪除此服務中保存的資料，無論您的 `RagCorpora` 使用哪種向量資料庫。這將停止此服務的計費。如需計費的更多資訊，請參閱 [Gemini Enterprise Agent Platform 上的 RAG Engine 計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing.md.txt)。

資料刪除後將無法復原。如要再次開始使用 RAG Engine，您必須呼叫 `UpdateRagEngineConfig` API 來更新層級，或將模式切換為 Serverless。

## 管理層級

如要讀取與更新您的層級，請使用 `GetRagEngineConfig` 與 `UpdateRagEngineConfig` API。如需如何使用這些 API 的程式碼範例，請參閱[在模式之間切換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/switching-modes.md.txt)頁面。
