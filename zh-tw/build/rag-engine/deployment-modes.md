---
title: "部署模式"
original_title: "Deployment Modes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/deployment-modes"
lastmod: "2026-11-20T00:25:16+00:00"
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
Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與 CMEK。不支援資料落地與 AXT 安全控制。

Gemini Enterprise Agent Platform 上的 RAG Engine 提供不同的部署模式來運作您的 RAG 執行個體。您選擇的部署模式，決定了資料的儲存位置、該儲存空間如何隨資料成長而擴展，以及您需要自行承擔多少基礎架構管理工作。瞭解這些模式的運作方式後，您就能為專案在簡便性、擴展性與成本之間選出適當的平衡。

RAG Engine 提供兩種部署模式：無伺服器 (Serverless) 與 Spanner。您可以在兩種模式之間無縫切換。每種模式內的資料與另一種模式保持隔離。

## 可用的部署模式

本節討論 RAG Engine 提供的兩種部署模式：

### 無伺服器模式

無伺服器模式是開始使用 RAG Engine 最經濟實惠、也最推薦的方式。它提供全代管、全球規模、企業級的資料庫，免除一切資料庫佈建與擴展作業。

- **最適合**：大多數使用者、快速上手，以及無需管理基礎架構設定即可無縫擴展。
- **主要功能**：無需管理層級。它會自動使用 RAG 代管的 Vector Search 作為預設向量資料庫，提供流暢、開箱即用的 RAG 體驗。

> [!NOTE]
> **注意：** 無伺服器模式不支援客戶自行管理的加密金鑰 (CMEK)。

在無伺服器模式下，RAG 代管資料庫用於管理 RAG 業務作業與儲存 RAG 資源。這些資源包括（但不限於）`RagCorpus`、`RagFiles`、`RagMetadata`、`DataSchema` 等。但它已無法再用於嵌入索引與向量搜尋。

使用者仍需另外選擇不同的向量資料庫。在無伺服器模式下，RAG Engine 預設會在您的專案中佈建一個 Vector Search 2.0 集合，用於嵌入索引與向量搜尋。與 Spanner 模式相比，在您的專案中佈建 Vector Search 2.0，能讓您完整掌握向量資料庫的使用量與成本。詳細比較請參閱 [Spanner 模式與無伺服器模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/deployment-modes.md.txt#spanner_mode_versus_serverless_mode) 一節。

### Spanner 模式

Spanner 模式會配置專屬的 Spanner 基礎架構，專門作為 RAG Engine 部署的基礎。它專為需要特定合規功能（如 CMEK）或專屬、隔離資料庫執行個體的工作負載而設計。若未明確選擇模式，系統會將 Spanner 模式指定為預設值。

使用 Spanner 模式時，您必須選取效能層級來管理基礎架構：

- **基本層級（預設）：** 固定、低運算量的經濟層級，適合實驗、小型資料量，或對延遲不敏感的工作負載。
- **擴展層級：** 提供正式環境規模的效能，並具備自動擴展功能。適合資料量龐大或對效能敏感的工作負載客戶。

## 資料隔離與模式切換

只要目前部署模式中沒有進行中的作業，RAG Engine 就能讓您切換專案的部署模式。您可以在兩種模式下都擁有資料。不過，同一時間只能啟用一種模式，且資料在各部署模式之間嚴格隔離。

您可以這樣想像：您的專案彷彿有兩個完全獨立的後端。您建立的資源（語料庫、匯入與上傳的檔案，以及解析後的嵌入）會永久綁定於建立當時所啟用的部署模式。任何直接提出或透過 Gemini 提出的檢索請求，也僅限於目前部署模式下存在的語料庫與檔案。在兩種模式之間切換，不會搬移您的資料，也不會刪除另一種模式中的資料。

![一張流程圖，顯示 RAG Engine 如何處理部署模式。統一的 API 會將請求路由至啟用中的無伺服器模式後端（含有 RagCorpus A 與 B），或未啟用的 Spanner 模式後端（含有 RagCorpus C）。圖中顯示資料嚴格隔離，且當其所屬模式未啟用時即會隱藏。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/rag-engine-deployment-modes.png)

如圖所示：

- **統一 API**：您使用完全相同的 Agent Platform RAG API 來建立與管理資源。API 會自動將您的請求路由至與目前部署模式相關聯的後端。
- **可見性**：若無伺服器模式處於啟用狀態，您的應用程式只能看到 RagCorpus A 與 B 並與之互動。在 Spanner 模式下建立的 RagCorpus C 仍安全保存，但會完全隱藏且無法供應用程式存取，直到您將專案模式切換回 Spanner 為止。
- **無資料遺失**：切換模式不會刪除您的資料，只是改變 API 所查看的「後端」。

## 管理您的部署模式

部署模式是專案層級的設定。您可以使用 `GetRagEngineConfig` 與 `UpdateRagEngineConfig` API 查看或變更目前模式。如何切換部署模式，以及如何為 Spanner 模式選擇適當的層級，詳情請參閱 [在模式之間切換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/switching-modes.md.txt) 頁面。

## 刪除資料並停止計費

由於資料在各模式之間隔離，清理資源與停止計費的流程會依資料所在位置略有不同。

- **刪除無伺服器資料：** 確認目前模式已設為無伺服器。呼叫 `ListRagCorpora` API 查看您的資源，然後使用 `DeleteRagCorpus` API 逐一手動刪除每個語料庫。
- **刪除 Spanner 資料（取消佈建）：** 確認目前模式已設為 Spanner。更新您的 `RagEngineConfig`，將 Spanner 層級設為 `Unprovisioned`。這會立即刪除您的專屬 Spanner 執行個體及其中的所有 RAG 資料，並停止 Spanner 模式的相關計費。注意：使用 Unprovisioned 層級刪除的資料無法復原。

## Spanner 模式與無伺服器模式比較

| 功能 | 無伺服器模式 | Spanner 模式 |
|---|---|---|
| 成本 | - 資源管理與協調調度免費。 - 向量資料庫依使用者選擇直接計費。 | - 定價依所選層級而定。包含資源管理與協調調度。 - 對於以 `RagManagedDb` 為向量資料庫選擇的所有語料庫，向量資料庫費用已涵蓋。 - 其餘語料庫的向量資料庫，則依使用者選擇的資料庫直接計費。 |
| 擴展 | 全代管自動擴展 | 需設定所選層級，但確實提供自動擴展層級。 |
| 隔離 | 儲存空間未隔離 | 提供儲存空間與效能隔離。 |
| CMEK | 目前無 CMEK | 提供 CMEK 支援 |
| VPC 安全控制 | 支援 | 支援 |
| 支援的向量資料庫 | - `Managed Vector Search 2.0`（預設） - Pinecone - Weaviate | - `RagManagedDb`（預設） - Managed Vector Search 2.0 - Vector Search 1.0 - Pinecone - Weaviate |

## 後續步驟

- 如要開始使用 RAG Engine，請參閱 [RAG 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart.md.txt)。
- 如要變更部署模式或更新 Spanner 模式的層級，請參閱 [在模式之間切換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/switching-modes.md.txt)。
- 如要刪除 Spanner 執行個體，請參閱 [更新為 Unprovisioned 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/switching-modes.md.txt#update-spanner-tier)。
- 如要進一步瞭解 Spanner 模式，請參閱 [管理 Spanner 模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/spanner-mode.md.txt)。
- 如要進一步瞭解無伺服器模式，請參閱 [無伺服器模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/serverless-mode.md.txt)。
- 如要瞭解定價，請參閱 [Gemini Enterprise Agent Platform 上的 RAG Engine 計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing.md.txt)。
