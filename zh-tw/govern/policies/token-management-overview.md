---
title: "token 管理總覽"
original_title: "Token Management Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/token-management-overview"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
> **註冊搶先預覽存取權**
>
> token 管理政策的支援即將推出。功能與時程可能變更。如需申請搶先存取權，請[在此註冊搶先預覽存取權](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform)。

## 總覽

token 管理政策讓您能監控並準確歸屬大型語言模型（LLM）的 token 使用量，並在整個企業的 AI 代理程式與應用程式之間強制執行共用的 token 預算。

當 AI 代理程式與 LLM 互動時，以請求數為基礎的速率限制（例如每秒請求數或每分鐘請求數）不足以控制支出或容量。單一一個傳送給 LLM 的 HTTP 請求，可能消耗十幾個到超過 100,000 個 token 不等。若沒有 token 層級的治理，單一一個失控的代理程式迴圈就可能耗盡共用的企業模型配額，並造成意料之外的成本暴增。為了管理 AI 支出，企業也需要為整個組織的使用者與部門設定模型配額預算。

透過 token 管理政策，您可以進行下列事項：

- 計算所有代理程式與模型互動中的輸入、輸出與快取 token 使用量。
- 將 token 消耗量與估算成本歸屬至與業務相關的群組、AI 應用程式與個別代理程式身分，涵蓋託管在 Gemini Enterprise Agent Platform 或任何其他模型託管平台上的模型。
- 即時強制執行共用的 token 預算，在 token 池的預算耗盡時發出門檻快訊，或回傳 HTTP `429 Too Many Requests`。
- 將精細的可觀測性遙測資料匯出至 Cloud Monitoring，並在 Cloud Logging 中彙總 token 使用量快訊。

## 運作方式

圖 1 顯示 token 管理政策如何在閘道層評估 LLM 請求與回應。
[![AI 代理程式透過 Agent Gateway 傳送 LLM 請求，閘道會先評估 token 彙總、預算與每 token 成本政策，再將流量轉送至模型。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/token-management-overview.svg)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/token-management-overview.svg) **圖 1.** token 管理政策在閘道層評估 LLM 流量（按一下放大）。

token 管理使用三種政策資源，協同運作來分類流量、強制執行 token 預算，並自訂成本計算：

- **token 彙總政策（`TokenAggregationPolicy`）：** 將傳入的代理程式至模型請求分類，並將其 token 消耗量彙總至邏輯上的 **token 群組**。分組可依據資源階層（專案範圍）、AI 應用程式、個別代理程式、目標模型，或 HTTP 請求標頭中傳入的自訂標記（包括 API 金鑰）。
- **token 預算政策（`TokenBudgetPolicy`）：** 定義 **token 池**，將 token 配額套用至您的 token 彙總政策所識別的一或多個 token 群組。每個 token 池會指定 token 數量上限、週期性重設視窗（每小時或每日）、選用的目標模型清單、快訊門檻，以及強制執行模式。
- **每 token 成本政策（`CostPerTokenPolicy`）：** 覆寫用來計算 Monitoring 中 `gcp.token_management.token.estimated_cost` 指標的預設各模型 token 定價。您可以設定預設模型價格的百分比折扣，或為輸入、輸出與快取 token 設定以美元計的自訂每 token 費率。

### 政策相依性與建立順序

token 管理對附加至同一個目標範圍的政策資源，強制執行嚴格的相依階層，順序如下：

1. 必須先建立 `TokenAggregationPolicy`，將目標範圍的請求分類至 token 群組。這項政策是取得精細、代理程式層級 token 使用量可觀測性的最低要求。
2. （選用）必須設定 `TokenBudgetPolicy`，才能對照 `TokenAggregationPolicy` 中識別的 token 群組限制 token 使用量。
3. （選用）只有在目標範圍已有對應的 `TokenBudgetPolicy` 時，才能建立 `CostPerTokenPolicy`。

刪除政策時，請依反向順序刪除：先刪 `CostPerTokenPolicy`，再刪 `TokenBudgetPolicy`，最後刪 `TokenAggregationPolicy`。

### 規則評估與預設比對

在 `TokenAggregationPolicy` 中，規則會依其列出的順序評估，第一個符合的規則勝出：

- **符合的流量：** 當代理程式請求符合某條規則的來源條件（AI 應用程式或代理程式身分）與目標條件（HTTP 標頭或模型供應商端點）時，其 token 使用量會歸屬至該規則的 token 群組（`tokenGroup`）。
- **全盤接收規則：** 您可以在規則清單末端放置一條比對區塊為空的規則，將所有剩餘流量歸屬至預設 token 群組，例如 `Default`。
- **未符合的流量：** 如果您未納入全盤接收規則，且某個請求不符合政策中的任何規則，其 token 消耗量會記錄在 Monitoring 的系統 `unmatched` 群組下。
- **未定義池的流量：** 如果您 token 預算政策（`TokenBudgetPolicy`）中的某個 `TokenPool` 將強制執行限制在特定模型，清單外模型的請求不會被阻擋，並會在 Monitoring 中以池名稱設為 `undefined` 的方式記錄。

## 支援的環境與模型

token 管理政策支援下列代理程式執行階段、Agent Gateway 部署與模型：

| 元件 | 支援的選項 |
|---|---|
| **AI 代理程式執行階段** | - 部署在 Google Kubernetes Engine (GKE) 上的代理程式。 - 部署在 Cloud Run 上的代理程式。 |
| **Agent Gateway 部署** | **您 Google Cloud 專案中的 Secure Web Proxy**：為所有代理程式至模型的請求強制執行輸出 token 治理。 |
| **模型** | 任何模型供應商的 Gemini、Anthropic 與 OpenAI API 相容模型： - **Gemini**：託管在 Agent Platform 或 Gemini 端點（例如 `aiplatform.googleapis.com`）上的 Gemini 模型。 - **Anthropic**：託管在 Agent Platform 或外部 Anthropic 端點上的 Claude 模型。 - **OpenAI API 相容模型**：Agent Platform 或外部供應商上的 OpenAI API 相容模型，例如 Amazon Bedrock 與 Azure AI Foundry。 |
| **彙總分組** | - Google Cloud 專案範圍。 - App Hub 中的 AI 應用程式 ID。 - API 金鑰與自訂 HTTP 請求標頭。 - 代理程式身分（Agent URN 或 SPIFFE ID）。 - 目標模型供應商端點。 |

## 政策強制執行流程

在標準速率限制中，每個請求在抵達後端之前都計為一個單位。但在 LLM 呼叫中，輸入與輸出 token 的總數只有在模型回應後才知道。為了處理這一點，Agent Gateway 會分兩個階段處理每個請求：

1. **預檢預算檢查（請求路徑）：**
   - 代理程式透過 Agent Gateway 將推論請求傳送至 LLM 端點。
   - 閘道對照您的 `TokenAggregationPolicy` 評估該請求，識別出符合的 `tokenGroup`，並在您的 `TokenBudgetPolicy` 中查詢相關聯的 `TokenPool`。
   - 如果該池的 token 預算已耗盡且已啟用嚴格強制執行，閘道會立即以 HTTP `429` 狀態碼拒絕該請求。如果該池仍有剩餘預算，或設定為僅快訊模式，閘道會將請求轉送至 LLM。
2. **token 對帳與遙測（回應路徑）：**
   - 當 LLM 端點回傳完成回應時，閘道會從回應酬載中擷取實際的 `input`、`output` 與 `cached` token 數量。
   - token 管理會將已消耗的 token 對照該池的 `maxTokens` 配額進行對帳。
   - 如果更新後的消耗量跨越您的警告門檻或達到預算的 100%，閘道會將警告寫入 Logging。
   - 閘道會將各代理程式的 token 消耗量（`gen_ai.client.token.usage`）與估算 token 成本（`gcp.token_management.token.estimated_cost`）指標匯出至 Monitoring。

請注意，輸出 token 數量只在 LLM 回應完成後才會記錄。因此，在某個池達到 `maxTokens` 之前已被放行的並行請求，可能會在後續請求被 HTTP `429` 阻擋之前就超過上限。為了避免意料之外的節流，請設定 `alertThreshold`（例如 `0.6` 或 `0.8`），並在啟用嚴格強制執行之前，先以 `validateOnly: true` 測試新政策。

## 相關治理控制項

下表顯示 token 管理政策如何與其他 Agent Platform 與 Google Cloud 治理控制項協同運作：

| 治理層 | 政策或機制 | 用途 |
|---|---|---|
| **存取控制** | [Identity and Access Management (IAM) 存取政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt) | 控制哪些代理程式身分（SPIFFE ID）獲授權連線至特定的 MCP 伺服器、工具與模型端點。 |
| **意圖與業務規則** | [語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt) | 在執行前，對照自然語言限制（NLC）與使用者意圖評估提議的工具呼叫。 |
| **內容安全** | [Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt) | 掃描提示詞與回應，偵測提示詞注入、越獄與敏感資料。 |
| **請求數速率限制** | 服務速率限制（`RateLimitPolicy`） | 透過限制每秒或每分鐘的 HTTP 請求數（`countLimit`），保護輸入負載平衡器與 Proxy 不受大量請求洪流影響。 |
| **LLM token 與成本治理** | **token 管理政策**（`TokenAggregationPolicy`、`TokenBudgetPolicy`、`CostPerTokenPolicy`） | 監控並歸屬 LLM token 使用量，並在代理程式群組與模型供應商之間強制執行共用的 token 預算（`maxTokens`）與成本覆寫。 |

## 限制

token 管理政策有下列限制：

- 每個專案目標範圍最多可附加一個 `TokenAggregationPolicy`、一個 `TokenBudgetPolicy` 與一個 `CostPerTokenPolicy`。
- 每個 `TokenAggregationPolicy` 最多支援 10 條彙總規則（`rules`），每個 `TokenBudgetPolicy` 最多支援 10 個 token 池。
- token 池支援 `HOURLY` 與 `DAILY` 重設週期；每日預算在太平洋時間午夜重設。
- Logging 只在 token 池跨越其設定的 `alertThreshold` 或達到 `maxTokens` 的 100% 時，才會產生記錄項目（`token_management_alert_logs`）。
