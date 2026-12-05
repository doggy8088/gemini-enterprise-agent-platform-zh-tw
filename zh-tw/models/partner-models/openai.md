---
title: "OpenAI"
original_title: "OpenAI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai"
lastmod: "2026-12-04T02:04:41+00:00"
---

> [!NOTE]
>
> **Private Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1), and the
> [Additional Terms for Generative AI
> Preview Products](https://cloud.google.com/trustedtester/aitos).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

OpenAI 合作夥伴模型已在 Gemini Enterprise Agent Platform 上以 Private Preview 形式提供。您可以透過 OpenAI Responses API 呼叫這些模型。

## 申請 Private Preview 存取權

如要申請 OpenAI 合作夥伴模型的 Private Preview 存取權，請聯絡您的 Google Cloud 客戶團隊。如果貴組織的政策限制了模型存取，請[在該政策中允許這個模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access)。

啟用模型前，請先查看 OpenAI 合作夥伴模型的[條款](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai.md.txt#terms)。

## 條款

以下為 Agent Platform 上 OpenAI 合作夥伴模型的預設條款。如果您另有協議或私人優惠，可能適用不同的條款。

- **OpenAI 條款：**[OpenAI Services Agreement - Google Cloud](https://terms-gcp.openai.chatgpt.site/) 是您與 OpenAI 之間針對 OpenAI 合作夥伴模型的預設協議。
- **Google Cloud 條款：**您與 Google 的協議適用於您對 Agent Platform 與其他 Google Cloud 服務的使用。這項協議包含本文件頂端公告所述的 Pre-GA 條款。

## 可用的 OpenAI 模型

Gemini Enterprise Agent Platform 上可用的 OpenAI 合作夥伴模型，包括 Astra、Sol、Terra 與 Luna 系列的旗艦模型。這些旗艦模型共用下列核心能力：

- **1,050,000-token 上下文視窗：** 支援最多 922,000 個輸入 token 和 128,000 個輸出 token。
- **多模態輸入：** 接受文字與圖片輸入，並傳回文字輸出。
- **可設定的推理投入程度：** 控制推論期間產生的推理 token 數量。
- **多區域端點：** 同時支援全球端點（`global`）與美國多區域端點（`us`）。
- **長上下文定價層級：** 超過 272,000 個輸入 token 的請求，將依長上下文定價費率計費。

### 模型系列

OpenAI 將這些模型分為四個不同的系列：

- **GPT Astra 系列：** 能力最高的合作夥伴模型，適用於複雜的多步驟推理、困難的工程工作，以及長時間運作的代理工作流程。
- **GPT Sol 系列：** 旗艦合作夥伴模型，專為自主程式設計、代理型工具調度與複雜的分析工作負載打造。
- **GPT Terra 系列：** 高輸送量、成本均衡的推理模型，專為一般企業工作負載與大量自動化打造。
- **GPT Luna 系列：** 低延遲合作夥伴模型，針對快速的互動式程式設計助理與對延遲敏感的企業工作負載最佳化。

## GPT Astra models

[GPT 6.2 Astra](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-2-astra.md.txt)（`gpt-6.2-astra`）是 OpenAI 的高能力合作夥伴模型（`gpt-6.2-astra`），專為要求嚴苛的專業工作打造，例如複雜的程式設計與遵循範本的交付成果。[GPT 6.0 Astra](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-astra.md.txt)（`gpt-6-astra`）是 OpenAI 能力最高的合作夥伴模型（`gpt-6-astra`），專為複雜的多步驟推理、困難的工程工作，以及長時間運作的代理工作流程打造。

## GPT Sol models

[GPT 6.2 Sol](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-2-sol.md.txt)（`gpt-6.2-sol`）是 OpenAI 快速且用途廣泛的合作夥伴模型（`gpt-6.2-sol`），專為日常專業工作打造，例如功能實作、偵錯、程式碼審查與重複性工作流程。[GPT 6.1 Sol](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-1-sol.md.txt)（`gpt-6.1-sol`）是 OpenAI 的旗艦合作夥伴模型（`gpt-6.1-sol`），專為自主程式設計、代理型工具調度與複雜的分析工作負載打造。

## GPT Terra models

[GPT 6.1 Terra](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-1-terra.md.txt)（`gpt-6.1-terra`）是 OpenAI 高輸送量、成本均衡的推理模型（`gpt-6.1-terra`），專為一般企業工作負載與大量自動化打造。

## GPT Luna models

[GPT 6.0 Luna](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-luna.md.txt)（`gpt-6-luna`）是 OpenAI 的低延遲合作夥伴模型（`gpt-6-luna`），針對快速的互動式程式設計助理與對延遲敏感的企業工作負載最佳化。

## 功能供應情況

Agent Platform 上的 OpenAI 模型公開了 OpenAI Responses API，同時以 Google Cloud Identity and Access Management（IAM）與 OAuth 2.0 憑證進行驗證。在 Private Preview 期間，直接 OpenAI API 的一部分代管工具、端點與功能在 Agent Platform 上不受支援。如需詳細的能力分析，請參閱 OpenAI 的 [Private Preview Feature Availability](https://openai-gcp-preview-feature-guide.openai.chatgpt.site/) 指南。

| 功能或能力 | Direct OpenAI API | Agent Platform (Private Preview) | 詳細資料 |
| API requests and endpoints ||||
|---|---|---|---|
| Responses API | 支援 | 支援 | 可在 `global` 與 `us` 多區域端點的 `publishers/openai/v1/responses` 使用。請參閱[呼叫 Responses API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/responses.md.txt)。 |
| Streaming responses | 支援 | 支援 | 使用伺服器傳送事件（SSE）串流增量文字與工具事件。 |
| Chat Completions, Assistants, Decisions, and Sandbox APIs | 支援 | 不支援 | Private Preview 期間僅提供 Responses API。不支援 Chat Completions、Assistants、Decisions API、Sandbox API 與遠端程式碼執行沙箱。 |
| Batch, background, and Realtime (WebSocket) APIs | 支援 | 不支援 | 不支援非同步 Batches、背景模式、串流恢復、輸入 token 計數，以及 Realtime API（WebSocket 連線）。 |
| Function calling and structured outputs | 支援 | 支援 | 支援用戶端平行與非同步函式呼叫、JSON Schema 結構化輸出，以及 JSON 模式。 |
| Configurable reasoning effort | 支援 | 支援 | 支援推理投入程度等級，以及跨輪次的加密推理 token。 |
| Reasoning summaries | 支援 | 支援 | 支援模型推理的摘要。 |
| Raw reasoning mode | 不支援 | 不支援 | 不支援原始推理模式。 |
| Client-side tools and search | 支援 | 支援 | 支援用戶端函式呼叫、平行工具呼叫、結構化函式引數、自訂工具、用戶端工具搜尋、用戶端執行的 MCP，以及用戶端殼層工具。 |
| Hosted OpenAI tools and Web Search | 支援 | 不支援 | 不支援代管的 Web Search、File Search、Code Interpreter、Vector Stores 與遠端 MCP 伺服器。工具在用戶端執行。 |
| Codex CLI and Codex Desktop App | 支援 | 支援（API 模式） | 使用 Google Cloud OAuth 憑證，在開發人員工作站上本機對 Agent Platform 端點執行。代管的 Codex Cloud 不受支援。 |
| Multimodal image and file inputs | 支援 | 支援 | 支援內嵌圖片輸入與直接的 PDF 文字擷取。 |
| Conversation compaction | 支援 | 支援 | 支援獨立的 `POST .../responses/compact` 端點，可將對話記錄壓縮為加密的壓縮項目。 |
| Prompt caching | 支援 | 支援 | 支援隱式與明確的提示詞快取。請參閱[提示詞快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai.md.txt#prompt-caching)。 |
| Flex mode | 支援 | 不支援 | 不支援 OpenAI flex 模式的定價與執行。 |
| Regional availability (APAC and EU) | 支援 | 不支援 | Private Preview 期間僅提供 `global` 端點與 `us` 多區域端點。不提供 APAC、EU 與單一區域端點。 |
| Legacy, media, Cyber, and specialty models | 支援 | 不支援 | 僅支援本頁列出的 GPT 6.0、6.1 與 6.2 合作夥伴模型。不支援舊版、圖片、語音與音訊、Cyber 及其他專門模型。 |
| Model Armor | 不適用 | 不支援 | Private Preview 期間，OpenAI 合作夥伴模型無法使用 Model Armor 安全篩選器。 |
| FedRAMP High | 不適用 | 不支援 | Private Preview 期間，OpenAI 合作夥伴模型不支援 FedRAMP High 授權。 |

## 提示詞快取

OpenAI 在模型中實作提示詞快取，而非在 Agent Platform 中。當您的請求重複使用相同的提示詞前綴時，提示詞快取可降低延遲與成本。

Agent Platform 上的 OpenAI 模型支援下列提示詞快取類型：

- **隱式快取：**模型會自動快取符合條件的提示詞前綴。您不需要變更請求。
- **明確快取：**您可以在 Responses API 請求中加入提示詞快取控制。這些控制可讓您選擇模型將提示詞的哪些部分寫入快取。

根據預設，快取項目的最短存留時間為 30 分鐘。模型可能會將快取項目保留更久。模型寫入快取或從快取讀取的 token，計費費率與標準輸入費率不同。如需瞭解費率，請參閱[定價](https://cloud.google.com/model-garden/partner-models/pricing)。

如需瞭解提示詞快取的運作方式、明確快取的請求欄位，以及如何組織提示詞，請參閱 OpenAI 的 [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) 文件。

## 資料記錄、資料保留與無人工審查

根據預設，Google Cloud 會記錄並保留提示詞與回應最多 30 天，以進行濫用監控。在 Private Preview 期間，Google 與 OpenAI 都不會對客戶的提示詞或回應進行人工審查。

- **Google Cloud 內預設的 30 天安全保留：** Agent Platform 上的 OpenAI 合作夥伴模型，在 Google 的 [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum) 中被指定為「Advanced AI」模型。啟用這些模型需要在 Model Garden 中進行一次性的專案同意。這項同意允許 Google Cloud 將提示詞與回應記錄在 Google 擁有的美國儲存空間中最多 30 天，僅用於偵測濫用與政策違規行為。
- **Private Preview 期間無人工審查：** 在 Private Preview 期間，Google 與 OpenAI 都不會使用人工審查人員評估客戶的提示詞、檔案輸入或模型回應。自動分類器與安全系統會在服務邊界內評估請求。
- **零模型訓練：** Google 與 OpenAI 都不會使用客戶的提示詞、輸入或回應來訓練、微調或改善任何 AI/ML 模型。

如需更多詳細資訊，請參閱[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)。

## 零資料保留（ZDR）

各個合作夥伴模型供應商可能會自行定義零資料保留的範圍、資格要求，以及請求與核准流程。如需更多資訊，請參閱[合作夥伴模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#partner-models)。

Google 未針對 OpenAI 合作夥伴模型定義零資料保留（ZDR）。如需瞭解 OpenAI 對 ZDR 的定義，請參閱[OpenAI 如何定義 ZDR](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai#zdr-definition)。

ZDR 僅適用於獲准之 Google Cloud 專案中的 OpenAI 合作夥伴模型，不適用於您在同一專案中使用的其他模型。

零資料保留（ZDR）是在 Google Cloud 專案層級設定，對於 Agent Platform 上的所有 OpenAI 合作夥伴模型，預設為關閉。在 ZDR 獲准並為您的專案啟用之前，請求仍須遵守 [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum) 規定的 30 天濫用監控記錄。此外，在 Model Garden 中啟用模型時，仍會顯示該增補條款的同意提示。ZDR 在您的專案中啟用後，Google Cloud 不會將 30 天濫用監控記錄套用至該專案中 OpenAI 合作夥伴模型的請求。

既有的直接 OpenAI API ZDR 核准，或在 API 請求中設定 `store: false`，都不會在 Agent Platform 上設定 ZDR。設定 `store: false` 會將請求設定為無狀態，但不會授予或保證 ZDR。ZDR 需要 OpenAI 的專案層級核准，並在導入期間確認。

### OpenAI 如何定義 ZDR

OpenAI 在下列 OpenAI 文件中說明 ZDR 的運作方式：

- [Data controls in the OpenAI platform](https://developers.openai.com/api/docs/guides/your-data#zero-data-retention)：OpenAI 對 ZDR 的定義與其他資料保留控制。
- [OpenAI on Google Cloud](https://developers.openai.com/api/docs/guides/google-cloud#data-retention)：Google Cloud 上 OpenAI 模型的資料保留。

### 申請 ZDR 並驗證啟用狀態

如要為您的 Google Cloud 專案啟用 ZDR，請按照下列步驟操作：

1. 聯絡您的 Google Cloud 客戶團隊，並提供您希望納入 ZDR 範圍的 Google Cloud 專案 ID 與專案編號。
2. 您的 Google Cloud 客戶團隊會將您的請求提交給 OpenAI。OpenAI 會審查並決定是否核准貴組織與指定專案的 ZDR。
3. OpenAI 核准 ZDR 並發出確認後，Google Cloud 會將 ZDR 設定套用到您獲准的 Google Cloud 專案。這項設定會在 24 小時內分發至所有服務基礎架構。
4. 分發完成後，ZDR 即會在獲准的 Google Cloud 專案中啟用。您可以查看 Model Garden 中模型頁面上的 **Zero Data Retention active** 橫幅，驗證 ZDR 是否已啟用。啟用模型時，也不再顯示 Advanced AI Safety Addendum 的同意提示。

另請參閱 [Agent Platform 與零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention)。

## 後續步驟

- 瞭解如何使用 [Responses API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/responses)。
- 在 [Connect OpenAI Codex to Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/codex) 中設定開發人員工具。
- 查看[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)與[零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention)。
- 在 OpenAI 的 [Private Preview Feature Availability](https://openai-gcp-preview-feature-guide.openai.chatgpt.site/) 指南中比較功能。
- 探索 OpenAI 的 [OpenAI on Google Cloud](https://developers.openai.com/api/docs/guides/google-cloud) 與 [Connect Codex to Google Cloud Vertex AI](https://developers.openai.com/codex/enterprise/connect-to-vertex-ai) 指南。
