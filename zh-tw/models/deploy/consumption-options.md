---
title: "用量選項"
original_title: "Consumption Options"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options"
lastmod: "2026-12-04T00:47:13+00:00"
---

Gemini Enterprise Agent Platform 提供多種選項，讓您在使用生成式模型時取得並使用運算資源。這些*用量選項*旨在滿足各種工作負載的需求，從初期原型開發到正式環境部署。選擇正確的選項，對於在效能、可靠性與成本之間取得平衡至關重要。

本指南詳述可用的用量選項，協助您將其對應到您特定的工作負載需求，並提供最佳化延遲、可用性與成本的策略。

## 用量選項

Gemini Enterprise Agent Platform 提供六種用量選項，針對不同的流量模式與業務需求量身打造：

| 用量選項 || 說明 | 適用對象 | 定價 |
|---|---|---|---|---|
| [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) || 在承諾期間內提供保證的輸送量 | 需要 SLA 的關鍵、穩態、持續運作工作負載 | 以承諾為基礎（提供 1 週、1 個月、3 個月與 1 年方案） |
| PayGo | [Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) | 彈性的隨用隨付選項，無需預先承諾。以支出為基礎的[使用層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt#usage-tiers-and-throughput)僅適用於 `global` 端點；`us` 與 `eu` 多區域端點及單一區域端點均不採用使用層級。 | 日常使用情境的預設選項，可彈性因應變動的流量需求 | 依 token 計價（標準費率） |
| PayGo | [Priority](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt) | 透過優先處理提供更高的可靠性，同時維持 PayGo 的彈性 | 需要比 Standard PayGo 更高可靠性與限制的重要工作負載 | 依 token 計價（進階費率） |
| PayGo | [Flex](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo.md.txt) | 具成本效益的選項，適合可容忍延遲的工作負載 | 可容忍較慢回應時間與較高節流，以換取較低價格的任務 | 依 token 計價（折扣費率） |
| [Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) || 在 Interactions API 上進行具狀態的非同步執行 | 可容忍最長 24 小時週轉時間的多輪自訂與第三方代理程式迴圈 | 依 token 計價（折扣費率） |
| [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) || 針對大量、非同步處理最佳化成本 | 需要在較長時間範圍內取得結果的大規模工作 | 依 token 計價（折扣費率） |

如需定價資訊，請參閱[定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 為您的工作負載選擇正確的選項

下列各節提供指引，協助您根據工作負載的特定需求與特性，選擇最合適的用量選項。

### 對延遲敏感的工作負載

組織在選擇正確的用量模型時，往往必須在可靠性與成本之間權衡。雖然 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 提供最高的可靠性，但如果您的流量有尖峰，可能造成利用率不足。同樣地，PayGo 雖然提供最大的彈性，卻無法保證服務品質。下列章節說明如何最佳地結合這些機制，以達到最佳成果：

1. **以 Provisioned Throughput 涵蓋基準流量。** 這能提升您保留容量的利用率，使其更具經濟效益，同時為您的核心流量提供保證的可靠性。為此，請執行下列操作：
   - 分析您分鐘級或秒級的流量模式。
   - 決定要由 Provisioned Throughput 涵蓋的流量量。它應涵蓋您優先順序最高的流量。
2. **以標準隨用隨付或 Priority 隨用隨付管理溢出流量**：依預設，超過 Provisioned Throughput 基準的流量（稱為*溢出流量*）由[標準隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)處理。如果您觀察到 TPM 限制以上的請求效能差異較大，可以透過[最佳化](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt#optimization-strategies)減輕該差異。[Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt) 讓您能以進階價格取得可靠的效能，但須受爬升限制約束。

### 非同步、大量工作負載

如果您有大量待處理的請求（例如有數百萬份文件要摘要），且不要求立即的延遲，您應將請求整理成 JSON 檔案或試算表，提交[批次工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt)。這適用於圖片標記、大量文件處理，或對歷史資料進行情感分析等使用情境。

這是大量推論最具成本效益的選項。

### 可容忍延遲、對成本敏感的工作負載

如果您需要處理應用程式可以等待回應的請求，但降低成本是優先考量，您應使用 [Flex 隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo.md.txt)。Flex PayGo 為不需要立即執行的請求提供較低的每 token 定價。此選項適用於離線分析、資料註記、產品型錄建置或翻譯等使用情境。

### 非同步、多輪代理式工作負載

當自訂或第三方代理程式執行可容忍最長 24 小時週轉時間的多步驟工作流程時，請選擇 [Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt)。與批次推論不同，此層級不需要輸入檔案，且支援在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 上以 `previous_interaction_id` 進行狀態鏈結。與 Flex PayGo 不同，它支援 Gemini 4 模型。如需計費詳情，請參閱[定價與計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt#pricing)。

## 最佳化策略

選定用量模型後，請使用下列策略進一步最佳化延遲、可用性與成本。

### 延遲

當您建構互動式應用程式時，延遲在使用者體驗中扮演關鍵角色。*延遲*是指模型處理您的輸入提示詞並生成對應輸出回應所需的時間。檢視模型的延遲時，請考量下列事項：

- *第一個 token 的時間（TTFT）*：模型在收到提示詞後，產生回應第一個 token 所需的時間。TTFT 對串流應用程式特別重要，因為在這類應用中，提供即時回饋至關重要。
- *最後一個 token 的時間（TTLT）*：模型處理提示詞並生成回應所需的總時間。

如要最佳化延遲：

- **為您的使用情境選擇正確的模型**：Gemini Enterprise Agent Platform 提供多種模型，各具不同的能力與效能特性。請仔細評估您在速度與輸出品質方面的需求，選擇最符合您使用情境的模型。如需可用模型清單，請參閱 [Gemini Enterprise Agent Platform Model Garden](https://console.cloud.google.com/agent-platform/model-garden)。
- **縮減提示詞大小**：撰寫清晰簡潔的提示詞，有效傳達您的意圖，不帶不必要的細節或冗餘。較短的提示詞可縮短您取得第一個 token 的時間。
- **限制輸出 token**：
  - 使用系統指令控制回應的長度。指示模型提供簡潔的答案，或將輸出限制在特定數量的句子或段落。此策略可縮短您取得最後一個 token 的時間。
  - 透過設定上限來限制輸出。使用 `max_output_tokens` 參數為生成的回應長度設定上限，避免輸出過長。延遲與生成的 token 數量成正比；生成的 token 越少，回應越快。不過請謹慎使用，因為這可能導致回應在句子中途被截斷。
- **使用 Provisioned Throughput**：如需最一致的效能，請使用 Provisioned Throughput。這能消除 PayGo 模型在流量繁忙時偶爾可能發生的「冷啟動」或排隊所造成的變異。
- **限制思考預算**：如果您使用的模型支援[思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)，您可以透過減少[思考預算](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking#budget)來降低延遲。透過限制模型在回答前生成的內部推理 token，您可以縮短整體處理時間。不過，您必須確保預算對任務的複雜度而言仍然足夠，以免降低答案品質。
- **為您的回應使用串流**：[串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt)能提升感知到的回應速度，並創造更具互動性的使用者體驗。透過串流，模型會在生成完整輸出之前就開始傳送回應。這讓您能即時處理輸出，立即更新使用者介面，並同時執行其他工作。

### 可用性

如要最佳化可用性：

- **實作重試邏輯**：針對 429 錯誤實作指數退避，特別是在使用 Standard PayGo 時。
- **使用混合實作**：如[為您的工作負載選擇正確的選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt#hybrid-strategy)所述，關鍵的正式環境應用程式不要只仰賴 PayGo。結合 Provisioned Throughput 與 PayGo，可提供對資源耗盡（429 錯誤）的最高保障。
- **管理您的 Provisioned Throughput 配額**：定期監控您的 TPM 消耗量，並在預期的流量事件（例如產品發表）之前增加 PT GSU。您可以使用[警示政策](https://docs.cloud.google.com/monitoring/alerts.md.txt)自動化監控。
- **使用全域端點**：使用[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#global-endpoint)，存取 Google 的全球容量池，減少區域容量限制造成的節流。以支出為基礎的 [Standard PayGo 使用層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt#usage-tiers-and-throughput)也僅適用於 `global` 端點。
- **盡可能平滑化您的流量以減少尖峰**：較高的 PayGo 流量速率（TPM）往往伴隨較高的節流率。
- **將流量轉移到離峰時段**：模型使用量整體而言通常遵循日夜模式。將您的工作負載時間平移到離峰時段或週末，可大幅提升可用性。

### 成本

如要最佳化成本：

- **適當調整 Provisioned Throughput 的規模**：您通常不需要佈建 PT 來涵蓋尖峰需求。為尖峰需求佈建會降低整體利用率並推高成本。請以涵蓋您流量中某個特定百分位數為目標，視您的風險容忍度而定，其餘部分交由 Standard PayGo 與 Priority PayGo 處理。
- **購買較長期的 Provisioned Throughput**：與 1 個月 PT 相比，1 年 PT 承諾的價格享有 26% 折扣，可帶來可觀的成本節省。您可以隨時變更與所購買 Provisioned Throughput GSU 關聯的模型，以運用我們最新的模型能力。
- **使用 Flex PayGo**：找出您管線中任何對延遲不敏感的部分（例如背景摘要、資料擷取），並將其移至 Flex PayGo，成本可降低約 50%。
- **使用批次處理**：對於處理大型資料集等非同步工作，批次處理比使用 Standard PayGo 依序處理請求便宜許多（50%）。
- **使用 Deferred 層級**：將非同步、多輪代理程式與背景呼叫路由至 [Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt)，無需準備批次輸入檔案即可降低 token 成本。
- **使用脈絡快取**：[脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview)有助於降低包含重複內容之請求的成本與延遲。將大型且常見的內容放在提示詞開頭，並在短時間內傳送具有相似前綴的請求，可提高快取命中率。
- **選擇價格較低的模型**：如果您的使用情境允許，請使用我們較小的模型之一，例如 Gemini Flash-Lite，其每 token 價格低於我們功能完備的重型模型。
