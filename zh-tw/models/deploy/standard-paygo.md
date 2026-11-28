---
title: "標準按量付費"
original_title: "Standard Paygo"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/standard-paygo"
lastmod: "2026-06-09T22:29:59+00:00"
---

標準按量付費（Standard PayGo）是使用 Gemini Enterprise Agent Platform 全套生成式 AI 模型的用量選項。Standard PayGo 讓您只需為實際消耗的資源付費，無需預先做出財務承諾。為了讓可擴充的工作負載獲得更可預測的效能，Standard PayGo 導入了用量層級制度。Agent Platform 會根據您的機構在過去連續 30 天內於符合資格的 Agent Platform 服務上的總支出，動態調整其基準吞吐量容量。隨著機構支出增加，系統會自動將您晉升至更高的層級，讓您能使用更多共用資源，並獲得更高的效能門檻。

## 用量層級與吞吐量

每個 Standard PayGo 用量層級都旨在提供基準吞吐量，以每分鐘 token 數（TPM）衡量，作為機構流量的可預測效能下限。吞吐量限制以傳送至全域端點的請求為準。使用全域端點是最佳做法，因為它能存取規模更大、跨多個區域的吞吐量容量池，並可將您的請求路由至可用容量最多的位置，以達到最佳效能。

您的流量並不會被嚴格限制在基準吞吐量上限之內。Agent Platform 會在盡力而為的基礎上，允許流量突增超過此限制。不過，在整個 Agent Platform 平台需求高漲的期間，這類超額突增流量的效能波動可能會較大。為了最佳化效能並盡量降低收到這類錯誤的可能性，另一項最佳做法是讓流量在一分鐘內盡量平均分散。請避免在秒級時間尺度上傳送尖峰式的請求。即使您每分鐘的平均用量低於限制，過高且瞬時的流量仍可能導致調節（throttling）。將 API 呼叫分散得更平均，有助於系統以可預測的方式管理您的負載，並提升整體效能。

Standard PayGo 提供下列層級：

| 模型系列 | 層級 | 客戶支出（30 天） | 流量 TPM（機構層級） |
|---|---|---|---|
| **Gemini Pro 模型** | Tier 1 | $10 - $250 | 500,000 |
|   | Tier 2 | $250 - $2000 | 1,000,000 |
|   | Tier 3 | \> $2000 | 2,000,000 |
| **Gemini Flash 與 Flash-Lite 模型** | Tier 1 | $10 - $250 | 2,000,000 |
|   | Tier 2 | $250 - $2000 | 4,000,000 |
|   | Tier 3 | \> $2000 | 10,000,000 |

表中所示的模型系列吞吐量限制，獨立適用於該系列中的每個模型。舉例來說，Tier 3 的客戶對 Gemini 2.5 Flash 擁有 10,000,000 TPM 的基準吞吐量，對 Gemini 2.0 Flash 則另有獨立的 10,000,000 TPM 基準吞吐量。某個限制的用量不會影響其他模型的吞吐量。每個層級沒有個別的每分鐘請求數（RPM）限制。不過，每個模型在每個區域仍適用[每分鐘 30,000 RPM 的系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas)。具有多模態輸入的 Gemini 請求，須遵守相應的系統速率限制，包括[圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding#supported-models)、[音訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding#supported-models)、[影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding#supported_models)與[文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/document-understanding#supported-models)。

若企業用途需要更高的吞吐量，請聯絡您的客戶團隊，瞭解自訂層級的相關資訊。

> [!NOTE]
> **注意：** 對於需要嚴格服務等級協議（SLA）、且無法容忍效能波動或調節的業務關鍵工作負載，我們建議使用 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput)。PT 提供專屬且有保證的容量，效能與可靠性更佳。

## 用量層級的運作方式

您的用量層級是由機構在過去連續 30 天內，於符合資格的 Gemini Enterprise Agent Platform 服務上的總支出自動決定。隨著機構支出增加，系統會將您晉升至吞吐量更高的層級。

### 支出計算

此計算涵蓋的服務範圍很廣，從所有 Gemini 模型系列的預測，到 Gemini Enterprise Agent Platform 的 CPU、GPU 與 TPU 執行個體，也包括以承諾為基礎的 SKU，例如 Provisioned Throughput。

#### 按一下以進一步瞭解納入支出計算的 SKU。

下表列出納入總支出計算的 [Google Cloud SKU](https://cloud.google.com/skus) 類別。

| 類別 | 納入的 SKU 說明 |
|---|---|
| **Gemini 模型** | 所有 Gemini 模型系列（例如 Pro、Flash 與 Lite 版本的 2.0、2.5、3.0），涵蓋所有模態（文字、圖片、音訊、影片）的預測，包括批次、長脈絡、微調與「思考」等變化形式 |
| **Gemini 模型功能** | 所有與 Gemini 功能相關的 SKU，例如快取、快取儲存空間與優先層級，涵蓋所有模態與模型版本 |
| **Agent Platform CPU** | 所有以 CPU 為基礎的執行個體系列（例如 C2、C3、E2、N1、N2 及其變體）上的線上與批次預測 |
| **Agent Platform GPU** | 所有 NVIDIA GPU 加速執行個體（例如 A100、H100、H200、B200、L4、T4、V100 與 RTX 系列）上的線上與批次預測 |
| **Agent Platform TPU** | 所有以 TPU 為基礎的執行個體（例如 TPU-v5e、v6e）上的線上與批次預測 |
| **管理與費用** | 所有與各種 Agent Platform 預測執行個體相關的「Management fee」SKU |
| **Provisioned Throughput** | 所有以承諾為基礎的 Provisioned Throughput SKU |
| **其他服務** | 專門服務，例如「LLM Grounding for Gemini... with Google Search tool」 |

### 驗證用量層級

如要驗證您機構的用量層級，請前往 Google Cloud 主控台的 Gemini Enterprise Agent Platform 儀表板。

### 驗證支出

如要查看您的 Agent Platform 支出，請前往 Google Cloud 主控台的 Cloud Billing。支出是在機構層級彙總。

[前往 Cloud Billing](https://console.cloud.google.com/billing)

## Resource Exhausted (429) 錯誤

若您收到 `429: Resource Exhausted` 錯誤，這並不表示您已達到某個固定配額，而是表示某個特定共用資源暫時出現高度爭用。我們建議實作指數退避重試策略來處理這類錯誤，因為在這個動態環境中，可用容量可能快速變化。除了重試策略之外，我們也建議使用全域端點。與區域端點（例如 us-central1）不同，全域端點會動態地將您的請求路由至當下可用容量最多的區域。這能讓您的應用程式存取規模更大、跨多個區域的共用容量池，大幅提高成功突增的可能性，並降低發生 429 錯誤的機率。

為了達到最佳效果，請將全域端點的使用與流量平滑化結合。請避免在秒級時間尺度上傳送尖峰式的請求，因為即使您每分鐘的平均用量在基準吞吐量限制之內，過高且瞬時的流量仍可能導致調節。將 API 呼叫分散得更平均，有助於系統以可預測的方式管理您的負載，並提升整體效能。如需更多關於如何處理 Resource Exhaustion 錯誤的資訊，請參閱[處理 429 錯誤指南](https://cloud.google.com/blog/products/ai-machine-learning/learn-how-to-handle-429-resource-exhaustion-errors-in-your-llms)與[錯誤碼 429](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429)。

### 監控吞吐量與效能

如要監控您機構的即時 token 消耗量，請前往 Cloud Monitoring 的 Metrics Explorer。

[前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)

如需更多關於監控模型端點流量的資訊，請參閱[監控模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-observability)。

請注意，用量層級是在機構層級適用。如需瞭解如何設定觀測範圍，以便在圖表中呈現機構內多個專案的吞吐量，請參閱[為多專案查詢設定觀測範圍](https://docs.cloud.google.com/stackdriver/docs/observability/scopes)。
