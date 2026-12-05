---
title: "Interactions API"
original_title: "Interactions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions"
lastmod: "2026-12-04T06:09:00+00:00"
---

Interactions API 提供統一且具狀態的介面，可使用 Gemini 模型與託管於 Gemini Enterprise Agent Platform 的代理程式，建構生成式 AI 應用程式與代理程式工作流程。`generateContent` API 仍與 Interactions API 並行獲得完整支援。

## 為什麼使用 Interactions API？

Interactions API 為建構生成式 AI 應用程式與代理程式工作流程提供多項關鍵優勢：

- **單一 API 同時支援模型與代理程式**：以統一的端點與模式，既可呼叫標準 Gemini 模型，也可直接呼叫專門的代理程式（例如 Gemini Deep Research Agent 與自訂託管代理程式）。
- **開箱即用的新功能**：例如可選的伺服器端對話狀態（使用 `previous_interaction_id`）、便於除錯與 UI 呈現的可觀察執行步驟，以及使用 `background=true` 的長時間執行任務背景執行。

## Interactions API 的運作方式

Interactions API 以 [`Interaction`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Interaction) 資源為核心。`Interaction` 代表對話或任務中的一個完整回合，作為工作階段記錄，內含依時間順序排列的執行 `steps`：

- **`user_input`**：該回合提供的輸入訊息、多模態檔案或工具結果。透過 `interactions.get` 擷取的已儲存互動會包含 `user_input` 步驟以提供完整脈絡，而 `interactions.create` 回應只會傳回該回合產生的步驟。
- **`thought`**：模型或代理程式在規劃回應時產生的中間推理摘要。
- **工具呼叫與結果步驟**：用戶端或伺服器端工具的叫用與輸出（例如 `function_call` 與 `function_result`）。
- **`model_output`**：模型或代理程式產生的最終文字、結構化 JSON 或多模態內容。

當您呼叫 [`interactions.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#CreateInteraction) 時，Agent Platform 會處理您的輸入、執行任何已設定的伺服器端工具或代理程式迴圈，並傳回產生的 `Interaction` 資源。Python、TypeScript/JavaScript 與 REST 的程式碼範例，請參閱 [Interactions API 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt)。

## 支援的模型

下列 Gemini 模型支援 Interactions API：

#### 點按展開支援的模型

- [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview
- [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)
- [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview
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
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)

除了前述清單中的 Gemini 模型之外，Interactions API 還支援下列生成式音樂模型：
\* `lyria-3-clip-preview` 與 `lyria-3-pro-preview`：用於高傳真音訊片段與完整歌曲創作的生成式音樂模型（僅在 `store=false` 的無狀態互動中支援）。

## 支援的代理程式

您可以透過 Interactions API 叫用下列代理程式，方法是指定 `agent` 參數而非 `model`：

- `antigravity-preview-05-2026`：通用型自主代理程式，專為多步驟推理、程式撰寫、檔案操作與工具使用而設計。
- `deep-research-preview-04-2026`：[Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt)，專為自主、多步驟的網路研究與綜整而設計。
- 部署於 Agent Platform 的[自訂託管代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt)。

## 功能與規格

下列各節說明 Interactions API 的核心功能、技術規格與營運注意事項。

### 狀態管理

Interactions API 預設會將互動儲存在伺服器上（`store=true`）7 天，讓您能以 `previous_interaction_id` 串連多回合對話，並執行非同步背景任務（`background=true`）。若要改用無狀態執行並支援 [Zero Data Retention (ZDR)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#customer-data-retention) 工作流程，請設定 `store=false`。詳情請參閱[管理工作階段儲存空間與對話狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#stateful-conversations)。

### 請求與多模態限制

Interactions API 對請求酬載與多模態輸入設有下列限制：

- **請求酬載限制**：同步與串流 `interactions.create` 請求的壓縮後 HTTP 請求酬載不得超過 256 MiB。當您使用 [Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt)（`service_tier="deferred"`，須同時設定 `background=true` 與 `store=true`）時，未壓縮的請求不得超過 9.75 MiB。
- **Cloud Storage 檔案的 URI 限制**：標準 Gemini 模型互動請求每個請求最多支援 100 個不重複的 Cloud Storage（`gs://`）URI，包括透過 `previous_interaction_id` 從先前對話回合延續而來的 URI。託管代理程式互動、Gemini Omni 模型與 Lyria 3 模型不受此 100 個 URI 限制。權限與多回合 URI 處理方式，請參閱[存取已上傳的 Cloud Storage 檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#access-storage-files)。
- **多模態項目與 token 限制**：標準 Gemini 模型接受與 `generateContent` 相同的各模態項目數量（圖片與 PDF 合計最多 3,000 個、音訊檔案最多 1,000 個、影片最多 10 部，納入純文字檔案時多模態檔案合計最多 6,500 個），並受模型 1,048,576-token 上下文視窗的限制。單一 Cloud Storage 檔案不得超過 2 GiB 減 500 KiB，公開 HTTP 或 HTTPS URL 不得超過 15 MiB。若要在單一請求中傳送超過 100 個檔案，請在請求酬載限制內以內嵌方式傳遞額外附件，或呼叫 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt)。

### 支援的工具與接地

Interactions API 中 Gemini 3 模型支援下列內建工具、接地提供者與搜尋功能：

- **[使用 Google 搜尋接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt) 與 [Web Grounding for Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise.md.txt)**：以 Google 搜尋或 Web Grounding for Enterprise 的即時網路資訊為模型回應接地。
- **Gemini Enterprise Agent Platform 上的 Agent Search 與 RAG Engine**：使用 Agent Search 與 RAG Engine，以私有企業資料存放區與文件存放庫為模型回應接地。
- **Exa Web Search**：以 Exa 搜尋 API 的網路搜尋結果為模型回應接地。
- **Parallel Web Search**：以 Parallel Web Systems 搜尋 API 提供的即時公開網路資料為模型回應接地。
- **[URL 脈絡](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt)**：擷取並分析提示詞中所含公開網路 URL 的內容。
- **[程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt)**：讓模型在安全、沙箱化的環境中產生並執行 Python 程式碼。
- **[電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt)**：啟用瀏覽器與使用者介面自動化工作流程。
- **[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)**：讓模型透過傳回結構化函式引數，連接到外部工具、API 與資料庫。

Interactions API 支援 Web Grounding for Enterprise 與使用 Google 搜尋接地。您對這些功能的使用另受其[服務專屬條款](https://cloud.google.com/terms/service-terms)約束。

### 計費

Interactions API 的使用量依 token 消耗量計費。

中斷或未完成請求的計費方式如下：

- **手動取消**：若互動在完成前被取消（例如送出取消請求），系統會就取消當下已消耗的 token 向您收費。
- **失敗的請求**：若互動請求因內部系統錯誤或後端故障而失敗，您無須為該失敗的請求付費。
- **[Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt)模型呼叫**：`service_tier="deferred"` 的模型呼叫按折扣費率計費。如要瞭解各回合結果的計費方式，請參閱[定價與計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt#pricing)。

### 安全性與法規遵循

Interactions API 支援下列[安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)、法規遵循認證與端點設定：

- **端點**：Interactions API 支援全域端點（`aiplatform.googleapis.com` 上的 `locations/global`）以及 `us` 與 `eu` 多區域端點（`aiplatform.us.rep.googleapis.com` 上的 `locations/us` 與 `aiplatform.eu.rep.googleapis.com` 上的 `locations/eu`）。不支援單一區域端點（例如 `us-central1` 或 `europe-west1`）。
- **[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)**：使用 `us` 與 `eu` 多區域端點（`locations/us` 與 `locations/eu`）時，Interactions API 同時支援 ML 處理（使用中）與靜態儲存互動資料（`store=true`）的資料落地。送往 `global` 端點的請求不提供資料落地保證。
- **客戶管理的加密金鑰 (CMEK)**：Interactions API 透過 `us` 與 `eu` 多區域中的[服務設定檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#serving-profiles)（`scope` 設定為 `INTERACTIONS_API`），支援[已儲存互動資料的 CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#cmek)。`global` 端點不支援 CMEK。
- **[VPC Service Controls (VPC-SC)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)**：Interactions API 支援 VPC-SC，協助保護您的 API 邊界並降低資料外洩風險。
- **[Access Transparency (AXT)](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt)**：Interactions API 支援 AXT 記錄，讓您在 Google 人員存取已儲存的互動內容時，獲得近乎即時的可見性。
- **安全性與法規遵循認證**：Interactions API 在 Google Cloud FedRAMP High 授權邊界內符合 [FedRAMP High](https://cloud.google.com/security/compliance/fedramp) 要求。Interactions API 不符合美國國防部 (DoD) Impact Level 5 (IL5) 或國際武器貿易條例 (ITAR) 的要求。

## 支援的 SDK

您可以使用統一的 Google Gen AI SDK 或直接 REST 呼叫來存取 Interactions API：

- **Python**：`google-genai` `2.3.0` 版或更新版本
- **TypeScript / JavaScript**：`@google/genai` `2.3.0` 版或更新版本
- **Go**：`google.golang.org/genai`
- **Java**：`com.google.genai:google-genai`

舊版 SDK（`google-cloud-aiplatform`、`@google-cloud/vertexai` 與 `google-generativeai`）不支援 Interactions API。

## 後續步驟

- 在 [Interactions API 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt)中安裝 Google Gen AI SDK 並執行您的第一個請求。
- 試用 [Interactions API 快速入門筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_interactions_api.ipynb)。
- 在 [Interactions API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt)中探索方法與資源結構定義。
- 瞭解如何[與託管代理程式互動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt)，以及[使用 Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt)。
- 在[使用 Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt)中，以折扣費率執行非同步背景模型呼叫。
