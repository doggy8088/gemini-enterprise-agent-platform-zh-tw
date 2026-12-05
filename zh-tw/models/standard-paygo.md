---
title: "標準隨用隨付（Standard PayGo）"
original_title: "Standard pay-as-you-go"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo"
lastmod: "2026-12-04T00:47:36+00:00"
---

標準隨用隨付（Standard PayGo）是使用 Gemini Enterprise Agent Platform 整套生成式 AI 模型（包括 Gemini 模型系列）的一種用量計費方式。

Standard PayGo 讓您只需為實際消耗的資源付費，無須預先做出財務承諾。為了協助在共用容量上擴展工作負載，Standard PayGo 導入了用量級距制度。Agent Platform 會根據您的機構在過去 30 天滾動期間內，於符合資格的 Agent Platform 服務上的總支出，動態調整該機構的優先處理量門檻。隨著機構支出增加，系統會自動將其提升至更高的級距，在共用容量池中享有更高的優先處理量門檻。Standard PayGo 在共用資源上執行，不保留專用容量，在高爭用期間也不保證處理量。若工作負載需要比 Standard PayGo 更穩定的效能，請考慮使用
[Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)。若需要專用且有保證的容量，請參閱 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。

## 用量級距與處理量

每個 Standard PayGo 用量級距都定義了一個機構層級的優先處理量門檻，以經消耗率調整的每分鐘 token 數（TPM）衡量，而非原始 token 計數。未超過所屬級距 TPM 門檻的請求，會優先於超額的突發流量取得共用容量；不過，實際處理量與可用性仍取決於共用池的即時需求，並不保證。處理量門檻適用於傳送至 `global` 端點的請求。使用 `global` 端點是最佳做法，因為它能存取全球的處理量容量池，並動態將您的請求路由至可用量最高的位置。

多區域端點（例如 `aiplatform.us.rep.googleapis.com` 與 `aiplatform.eu.rep.googleapis.com` 上的 `us` 與 `eu`）會將機器學習處理限制在特定的管轄邊界內。雖然多區域端點會彙集該地理範圍內多個資料中心的容量，但它們在 Standard PayGo（不含用量級距）下運作，使用各自獨立的區域容量池，不共用 `global` 端點以花費為基礎的用量級距或全球處理量容量（請參閱[受支援功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt#capabilities-and-features)）。單一區域端點（例如 `us-central1` 或 `us-east5`）僅限於單一資料中心叢集，容量餘裕最低。如果您的工作負載不受嚴格的資料落地要求限制，請使用 `global` 端點，以完整運用所屬級距的優先處理量門檻並最大化餘裕。如需設定多區域端點的詳細資訊，請參閱
[多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#multi-region-endpoints)。

您的流量並不會被嚴格限制在所屬級距的 TPM 門檻之內。當共用容量有餘裕時，Agent Platform 會視情況處理超過此門檻的流量。在 Agent Platform 整體需求高漲期間，超額的突發流量會比級距門檻內的流量更早被節流，且所有共用池流量都可能遇到較高延遲或 `429` 錯誤。為了將節流降到最低，請讓流量在一分鐘內盡量平均分散，避免在秒級尺度上出現尖銳的突發尖峰。即使您的每分鐘平均用量在所屬級距的 TPM 門檻之內，過高的瞬時流量仍可能導致節流。

Standard PayGo 提供下列級距：

| Model family | Tier | Customer spend (30 days) | Traffic TPM (org-level) |
|---|---|---|---|
| **Gemini Pro、Neon、Carbon 與 Argon 模型** | Tier 1 | $10 - $250 | 500,000 |
|   | Tier 2 | $250 - $2,000 | 1,000,000 |
|   | Tier 3 | $2,000 - $50,000 | 2,000,000 |
|   | Tier 4 | \> $50,000 | 10,000,000 |
|   | Custom Tier | 如需詳細資訊，請聯絡您的業務團隊 ||
| **Gemini Flash、Flash-Lite 與 Hydrogen 模型** | Tier 1 | $10 - $250 | 2,000,000 |
|   | Tier 2 | $250 - $2,000 | 4,000,000 |
|   | Tier 3 | $2,000 - $50,000 | 10,000,000 |
|   | Tier 4 | \> $50,000 | 50,000,000 |
|   | Custom Tier | 如需詳細資訊，請聯絡您的業務團隊 ||

表中針對某個模型系列顯示的處理量門檻，會獨立適用於該系列中的每個模型。例如，處於 Tier 3 的機構，其 Gemini 3.5 Flash 的優先處理量門檻為 10,000,000 TPM。某個模型門檻的用量不會影響其他模型的處理量。各級距沒有另外的每分鐘請求數（RPM）限制。帶有多模態輸入的 Gemini 請求，須遵守對應的
[系統速率限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#multimodal-input-quotas)。

這些 TPM 門檻衡量的是*經消耗率調整的* token，而非原始 token 計數。Agent Platform 會使用與 Provisioned Throughput 相同的每模型[消耗率](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput.md.txt#gsu-burndown-rate)來計算 token 用量：

- **快取輸入 token**：隱含或明確[脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)的讀取會以折扣費率計入，使用模型的快取消耗率。例如，在 90% 的快取折扣下，每個快取輸入 token 在 TPM 門檻中只計為 0.1 個 token。快取命中可讓您在相同門檻內處理更多原始輸入 token。
- **輸出與多模態 token**：輸出 token（包括思考 token）與非文字輸入 token 會使用模型的消耗率乘數計入。

如要查看每個模型的確切乘數與快取折扣，請參閱[受支援模型與消耗率](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)。

> [!NOTE]
> **注意：** 對於需要嚴格服務等級協議（SLA）、且無法容忍效能變異或節流的關鍵任務工作負載，請使用 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。Provisioned Throughput 提供有保證的容量，以及一致的效能與可靠性。

## 用量級距的運作方式

您的用量級距由系統自動決定，依據的是您的機構在過去 30 天滾動期間內，於符合資格的 Agent Platform 服務上的總支出。隨著機構支出增加，系統會將您提升至更高的級距，享有更高的優先處理量門檻。

### 支出計算

此計算涵蓋的服務範圍很廣，從所有 Gemini 模型系列的預測，到 Agent Platform 的 CPU、GPU 與 TPU 執行個體，也包括以承諾為基礎的 SKU，例如 Provisioned Throughput。

#### 按一下以進一步瞭解支出計算所包含的 SKU。


下表列出總支出計算所包含的
[Google Cloud SKU](https://cloud.google.com/skus) 類別。

| Category | Description of included SKUs |
|---|---|
| **Gemini Models** | 所有 Gemini 模型系列（例如 Gemini 2.5、Gemini 3 與 Gemini 4 模型，包括 Pro、Flash、Flash-Lite、Neon、Hydrogen、Carbon 與 Argon 變體）在所有模態（文字、圖片、音訊、影片）上的預測，包括批次、長上下文、微調與思考等變體 |
| **Gemini Model Features** | 所有與 Gemini 功能相關的 SKU，例如快取、快取儲存空間與 Priority Tiers，涵蓋所有模態與模型版本 |
| **Agent Platform CPU** | 所有以 CPU 為基礎的執行個體系列（例如 C2、C3、E2、N1、N2 及其變體）上的線上與批次預測 |
| **Agent Platform GPU** | 所有 NVIDIA GPU 加速執行個體（例如 A100、H100、H200、B200、L4、T4、V100 與 RTX 系列）上的線上與批次預測 |
| **Agent Platform TPU** | 所有以 TPU 為基礎的執行個體（例如 TPU-v5e 與 v6e）上的線上與批次預測 |
| **Management \& Fees** | 所有與各種 Agent Platform 預測執行個體相關的「Management fee」SKU |
| **Provisioned Throughput** | 所有以承諾為基礎的 Provisioned Throughput SKU |
| **Other Services** | 專門服務，例如「LLM Grounding for Gemini... with Google Search tool」 |

### 驗證用量級距

如要驗證您機構的用量級距，請前往 Google Cloud 控制台的 Agent Platform Dashboard。如要在資訊主頁上查看用量級距，您需要在專案上擁有
[Agent Platform Viewer 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.viewer)
（`roles/aiplatform.viewer`），並在帳單帳戶上擁有
[Billing Account Viewer 角色](https://docs.cloud.google.com/billing/docs/how-to/billing-access.md.txt)
（`roles/billing.viewer`）。

[前往 Agent Platform Dashboard](https://console.cloud.google.com/agent-platform/dashboard)

### 驗證支出

如要查看您的 Agent Platform 支出，請前往 Google Cloud 控制台的 Cloud Billing。支出會在機構層級彙總。

[前往 Cloud Billing](https://console.cloud.google.com/billing)

## Resource Exhausted (429) 錯誤

如果您收到 `429` 錯誤，這並不表示您已達到固定的配額上限，而是表示某個特定的共用資源正暫時處於高爭用狀態。請實作指數退避重試策略來處理這類錯誤，因為在這個動態環境中，可用性可能迅速變化。

除了重試策略之外，也請評估您的端點選擇：

- **`global` 端點（建議）**：`global` 端點會將請求動態路由至 Google 全球的資料中心機群，彙集全球處理量容量並平滑地區性的尖峰。這能提供最高的可用性，並大幅降低發生 `429` 錯誤的可能性。
- **多區域端點（例如 `us` 與 `eu`）**：多區域端點會彙集特定地理邊界內多個資料中心的容量。雖然其容量大於單一區域，但無法存取全球容量。如果您的應用程式使用多區域端點，且在尖峰期間遇到 `429` 錯誤，請評估您的資料治理政策是否允許將非敏感或一般工作負載路由至 `global` 端點，或考慮使用 [Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt) 或 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。
- **單一區域端點（例如 `us-central1`）**：單一區域端點僅限於特定的叢集位置，在負載爭用下最容易遇到 `429` 錯誤。請避免將高處理量的 Standard PayGo 工作負載固定在單一區域端點上，除非是為了與對延遲敏感的運算資源共置而有此必要。

為了獲得最佳效果，請將 `global` 端點的使用與流量平滑化結合。避免在秒級尺度上出現尖銳的突發尖峰，因為即使您的每分鐘平均用量在所屬級距的優先處理量門檻之內，過高的瞬時流量仍可能導致節流。將 API 呼叫更平均地分散，有助於系統以可預測的方式管理您的負載，並提升整體效能。如需處理 Resource Exhaustion 錯誤的詳細資訊，請參閱
[Build Resilient LLM Applications and Reduce 429 Errors](https://cloud.google.com/blog/products/ai-machine-learning/reduce-429-errors-on-vertex-ai)
與[錯誤碼 429](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429.md.txt)。

## 支援的模型

下列[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)的 Gemini 模型，以及任何對應的[監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use)模型，皆支援
[含用量級距的 Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt#usage-tiers-and-throughput)：

#### 按一下以展開支援的模型

- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

下列 [GA](https://cloud.google.com/products#product-launch-stages) Gemini 模型也支援 Standard PayGo，但用量級距不適用於這些模型：

- [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [Gemini 3.1 Flash-Lite Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt)
- [Gemini 3.5 Transcribe](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt)

這些級距不適用於 preview 模型。最準確且最新的資訊，請參閱各模型的官方文件。

### 監控處理量與效能

如要監控您機構的即時 token 消耗量，請前往 Cloud Monitoring 的 Metrics Explorer。

[前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)

如需監控模型端點流量的詳細資訊，請參閱
[監控模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-observability.md.txt)。

用量級距適用於機構層級。如需瞭解如何設定觀測範圍，以便在圖表中呈現機構內多個專案的處理量，請參閱 [Configure observability scopes for multi-project queries](https://docs.cloud.google.com/stackdriver/docs/observability/scopes)。

## 後續步驟

<br />

Resource

### [Agent Platform 配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)


與 Agent Platform 相關的配額與限制，不含產品專屬的限制。

Overview

### [Google Cloud 配額](https://docs.cloud.google.com/docs/quotas/overview.md.txt)


瞭解 Google Cloud 如何限制您的 Google Cloud 專案可使用的資源量，以及配額如何適用於各種資源類型，包括硬體、軟體與網路元件。
