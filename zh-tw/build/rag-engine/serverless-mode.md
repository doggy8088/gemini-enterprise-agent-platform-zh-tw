---
title: "Serverless 模式"
original_title: "Serverless mode"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/serverless-mode"
lastmod: "2026-11-20T00:25:24+00:00"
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

Serverless 模式是開始使用 RAG Engine 的建議方式。它提供全代管且高度可擴充的資料庫，作為 RAG Engine 資源的後端，無需費心佈建或管理任何基礎架構設定。它能快速完成導入，適合大多數使用者，包括企業規模的應用。

Serverless 模式為預覽功能，目前僅在 `us-central1` 提供。它開放給所有人使用，無需加入許可清單。

在 Serverless 模式下，您的 RAG Engine 關鍵使用者歷程（CUJ）與 Spanner 模式相同，但有以下主要差異：

1. 使用 Serverless 模式時，無法選擇 `RagManagedDb` 作為向量資料庫。新的預設向量資料庫改為全代管且高度可擴充的 `RagManagedVertexVectorSearch`。如需進一步瞭解此向量資料庫，請參閱[搭配 RAG 使用 Vector Search 2.0](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-rag-managed-vertex-ai-vector-search.md.txt)。
2. Serverless 模式不支援 Customer-managed encryption keys (CMEK)。

## 切換至 Serverless 模式

如要將 Serverless 模式切換為您選擇的部署模式，請參閱[切換您的模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/switching-modes.md.txt)頁面。

## 刪除您的資料

如要從 Serverless 部署模式中刪除您的資料，請按照下列步驟操作：

1. 確認您的使用中模式已設定為 Serverless。
2. 呼叫 `ListRagCorpora` API，查看此模式下的資源，
3. 使用 `DeleteRagCorpus` API 逐一刪除每個語料庫。

## 定價

使用 Serverless 部署模式無需額外付費。不過，如果您有使用中的 Spanner 模式，仍可能需要為其付費。此外，您選擇的模型、重新排名與 RAG Engine 上的向量儲存也可能產生費用。如需更多資訊，請參閱 [Gemini Enterprise Agent Platform 上的 RAG Engine 計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing.md.txt)頁面。
