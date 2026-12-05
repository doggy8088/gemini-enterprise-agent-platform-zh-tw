---
title: "遷移至最新版 Gemini"
original_title: "Migrate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate"
lastmod: "2026-12-04T00:47:36+00:00"
---

<br />

本指南說明如何將應用程式更新至最新版 Gemini。本指南假設您的應用程式已使用舊版 Gemini。如要瞭解如何開始在 Gemini Enterprise Agent Platform 中使用 Gemini，請參閱
[開始使用 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt)。

本指南不涵蓋如何將應用程式從
Vertex AI SDK 切換至目前的 Google Gen AI SDK。如需該資訊，請參閱我們的 [Vertex AI SDK 遷移指南](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations/genai-vertexai-sdk)。

## 預期會有哪些變更？

將大多數生成式 AI 應用程式更新至最新版 Gemini，只需要少量程式碼或提示詞變更。不過，某些應用程式可能需要調整提示詞。在未先使用新版本測試提示詞之前，很難預測這些變更。建議在全面遷移前進行徹底測試。如需建立有效提示詞的訣竅，請參閱我們的[提示詞策略指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies)。
使用我們的[提示詞健康檢查清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt#prompt-health-checklist)協助找出並修正提示詞問題。

### token 數量回報更新

您可能會發現回報的 token 數量出現預期中的增加，因為升級後的基礎架構現在能準確擷取所有請求元件，包括先前舊系統少算的複雜中繼資料，例如 Response Schemas 與 Function Calling。

只有在因應某些[重大變更](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate#breaking-changes)或使用新的 Gemini 功能時，您才需要大幅變更程式碼。

## 應該遷移至哪個 Gemini 模型？

您使用的 Gemini 模型取決於應用程式的需求：

| Feature | [3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) | [3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) | [3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) | [3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) | [3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) | [3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) | [4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) | [4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) | [4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) | [4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) |
|---|---|---|---|---|---|---|---|---|---|---|
| Launch stage | Preview | GA | GA | GA | GA | GA | GA | GA | GA | GA |
| Input modalities | Text, Image, Audio, Video | Text, Image, Audio, Video | Text, Image, Audio, Video | Text, Image, Audio, Video | Text, Image, Audio, Video | Text, Image, Audio, Video | Text, Image, Audio, Video | Text, Image, Audio, Video | Text, Image, Audio, Video | Text, Image, Audio, Video |
| Output modalities | Text | Text | Text | Text | Text | Text | Text | Text | Text | Text |
| Context window, total token limit | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 |
| Output context length | 65,536 | 65,536 | 65,536 | 65,536 | 65,536 | 65,536 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 |
| [Grounding with Google Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Code execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Implicit context caching (in-memory)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Implicit context caching (durable)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Explicit context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Fine-tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) |   |   |   |   |   |   |   |   |   |   |
| Latency |   |   |   |   |   |   |   |   |   |   |
| [Retirement date](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt) |   | July 21, 2027 or later | May 19, 2027 or later | January 28, 2027 | January 28, 2027 | September 2, 2027 or later |   |   | October 13, 2027 or later |   |

## 開始遷移前

開始遷移程序前，您應考量下列事項：

- [資訊安全 (InfoSec)、治理與法規核准](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#infosec-and-governance)
- [地點可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#location-availability)
- [依型態與 token 化方式而異的定價差異](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#pricing-differences)
- [購買或變更 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#provisioned-throughput)
- [監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#supervised-fine-tuning)
- [迴歸測試](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#regression-testing)

### InfoSec、治理與法規核准


請及早取得資訊安全 (InfoSec)、風險與合規團隊的核准。涵蓋任何特定的風險與合規規則，特別是在醫療保健與金融等受監管產業中。

> [!CAUTION]
> **警告：** 安全性控制的支援程度因模型而異。各 Gemini 模型的支援等級詳情，請參閱[安全性控制指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。

### 地點可用性


Gemini Enterprise Agent Platform 上的 Google 與合作夥伴模型及生成式 AI 功能，可透過特定的[區域端點](https://cloud.google.com/about/locations)與[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations#global-endpoint)使用。全域端點涵蓋全球各地，與單一區域相比，可用性與可靠性更高。


各模型的區域端點可用性各不相同。如需各模型的詳細資訊，請參閱我們的[地點指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。

### 依型態與 token 化方式而異的定價差異


每個 Gemini 模型的定價各不相同。我們的
[定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)列出各模型所有型態 (文字、程式碼、圖片、語音等) 的費用。

> [!NOTE]
> **注意：** Gemini 2 與後續模型依輸入與輸出的 token 計價。

### 購買或變更 Provisioned Throughput 訂單


如有需要，請[購買更多 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#place-an-order)或[變更現有的 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#change-order)。

### 監督式微調


最新版 Gemini 模型提供更佳的輸出品質。這可能表示您的應用程式不再需要微調模型。如果您的應用程式使用舊版 Gemini 模型的[監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning)，請先在不微調的情況下使用最新版模型測試應用程式，並評估結果。


如果您選擇使用監督式微調，您無法將現有的微調模型從舊版 Gemini 版本移轉。您需要為新版 Gemini 版本執行新的微調工作。


微調新的 Gemini 模型時，請從預設的微調設定開始。不要重複使用先前 Gemini 版本的超參數值，因為微調服務已針對最新版最佳化。重複使用舊設定不太可能得到最佳結果。

### 迴歸測試


升級至最新版 Gemini 版本時，您需要三種主要類型的迴歸測試：

1. **程式碼迴歸測試：** 從軟體工程與開發人員維運 (DevOps) 角度進行的迴歸測試。這類迴歸測試**一律必須執行**。
2.
   **模型成效迴歸測試：** 從資料科學或機器學習角度進行的迴歸測試。這表示確保新版 Gemini 模型提供的輸出，至少維持與先前版本相同水準的品質。


   模型成效迴歸測試是在系統或其基礎模型變更時進行的模型評估。包括：
   - **離線成效測試：** 根據各種模型輸出品質指標，在專用實驗環境中斷言模型輸出品質的測試。
   - **線上模型成效測試：** 根據隱含或明確的使用者意見回饋，在即時線上部署中斷言模型輸出品質的測試。
3. **負載測試：** 這些測試檢查應用程式同時處理大量請求的表現。**使用 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 的應用程式必須進行負載測試**。

## 如何遷移至最新版本

下列各節概述遷移至最新版 Gemini 版本的步驟。為了獲得最佳結果，請依序完成這些步驟。

### 1. 記錄模型評估與測試需求

1. 準備重複執行您最初建構應用程式時進行的任何相關評估，以及此後進行的任何評估。
2. 如果您目前的評估未完全涵蓋或衡量應用程式執行的所有工作，請設計並準備更多評估。您可以使用我們的[評估手冊](https://github.com/GoogleCloudPlatform/applied-ai-engineering-samples/tree/main/genai-on-vertex-ai/gemini/evals_playbook)與[評估配方](https://github.com/GoogleCloudPlatform/applied-ai-engineering-samples/tree/main/genai-on-vertex-ai/gemini/model_upgrades)協助您入門。
3. 如果您的應用程式涉及 RAG、工具使用、複雜的代理型工作流程或提示詞鏈，請確保現有的評估資料能讓您獨立評估每個元件。如果不能，請為每個元件收集輸入與輸出的範例。
4. 如果您的應用程式至關重要，或是較大的使用者即時系統的一部分，請納入線上評估。

### 2. 升級程式碼並執行測試

升級程式碼需要三項主要變更：

- [升級至 Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#upgrade-sdk)
- [變更您的 Gemini 呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#change-calls)
- [修正重大程式碼變更](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#breaking-changes)

下列各節將更詳細地說明這些變更。

#### 升級至 Google Gen AI SDK

如果您的 Gemini 1.x 應用程式使用 Vertex AI SDK，請切換至
Google Gen AI SDK。如需詳細資訊，包括使用
Google Gen AI SDK 進行類似呼叫的程式碼範例，請參閱我們的 [Vertex AI SDK 遷移指南](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations/genai-vertexai-sdk)。2026 年 6 月之後發布的 Vertex AI SDK 版本將不支援 Gemini，而新的 Gemini 功能僅在 Google Gen AI SDK 中提供。

我們強烈建議更新至 `google-genai` SDK `2.0.0` 版或更新版本，以充分運用 Gemini 3.5 Flash 與後續模型的所有新功能。

如果您不熟悉 Google Gen AI SDK，請參閱 [Getting started with
Google Generative AI using the Google Gen AI SDK](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/sdk/intro_genai_sdk.ipynb)
筆記本。

#### 變更您的 Gemini 呼叫

更新您的預測程式碼，以使用最新版 Gemini 模型之一。至少，這表示變更模型端點名稱。

確切的程式碼變更會依您建構應用程式的方式而異，特別是您使用的是 Google Gen AI SDK 還是
Vertex AI SDK。

進行程式碼變更後，請執行程式碼迴歸測試與其他軟體測試，確保程式碼如預期般運作。這個步驟檢查程式碼是否能運作，但不檢查模型回應的品質。

#### 修正重大程式碼變更

- **Dynamic retrieval**：切換至使用 [Grounding with Google Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt#dynamic-retrieval)。這項功能需要 [Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview.md.txt)，Vertex AI SDK 不支援。
- 內容篩選器：請注意[預設內容篩選器設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt#how_to_configure_content_filters)。如果您的程式碼依賴已變更的預設值，請變更程式碼。
- [**`Top-K` token 取樣參數**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt#top-k)：`gemini-1.0-pro-vision` 之後的模型不支援變更 `Top-K` 參數。
- **Thinking**：Gemini 3 Pro 與後續模型使用 `thinking_level` 參數，而非 `thinking_budget`。如需詳細資訊，請參閱 [Control model thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#budget)。
- **Thought signatures**：對於 Gemini 3 Pro 與後續模型，如果某個回合預期會有思考簽章卻未提供，模型會傳回錯誤，而非警告。請參閱 [Thought signatures](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)。
- **Media resolution and tokenization**：Gemini 3 Pro 與後續模型對媒體 token 化使用可變序列長度，而非 Pan and Scan，且圖片、PDF 與影片有新的預設解析度與 token 成本。請參閱 [Image understanding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt#image-tokenization) 與 [Video understanding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#video-tokenization)。
- **Usage metadata**：對於 Gemini 3 Pro 與後續模型，`usage_metadata` 中的 PDF token 數量會以 `IMAGE` 型態回報，而非 `DOCUMENT`。
- **Image segmentation**：Gemini 3 Pro 與後續模型不支援圖片分割。
- **Multimodal function responses**：對於 Gemini 3 Pro 與後續模型，您可以在函式回應中納入圖片與 PDF 資料。請參閱 [Multimodal function responses](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#mm-fr)。
- **PDF processing**：對於 Gemini 3 Pro 與後續模型，處理掃描的 PDF 時，預設不會使用 OCR。

在這個步驟中，只專注於程式碼變更。您之後可能需要進行其他變更，但請等到開始評估後再進行。完成評估後，根據評估結果考量這些調整：

- 如果您要從動態擷取切換，您可能需要調整系統指示，以控制何時使用 Google Search (例如 `"Only generate queries for the Google Search tool if the
  user asks about sports. Don't generate queries for any other topic."`)。不過，請等到評估後再變更提示詞。
- 如果您使用了 `Top-K` 參數，請調整其他 token 取樣參數，例如 [`Top-P`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt#top-p)，以獲得類似結果。

### 3. 執行離線評估

重複執行您最初開發及發布應用程式時進行的評估、此後進行的任何離線評估，以及您在[步驟 1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#document-requirements)中找出來的任何額外評估。如果您仍覺得評估未完全涵蓋應用程式的範圍，請進行進一步評估。

如果您沒有自動化方式來執行離線評估，請考慮使用
[Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)。

如果您的應用程式使用微調，請在使用最新版 Gemini 重新微調模型前，先進行離線評估。最新版模型提供更佳的輸出品質，這可能表示您的應用程式不再需要微調模型。

### 4. 評估評估結果並調整提示詞與超參數

如果離線評估顯示應用程式的成效較差，請改善應用程式，直到其成效與舊版模型相當。方法如下：

- 迭代精修提示詞以提升成效 (「Hill Climbing」)。如果您不熟悉爬山演算法，請參閱 [Vertex Gemini hill
  climbing online training](https://cloudonair.withgoogle.com/events/vertex-gemini-hill-climbing-your-way-to-optimal-prompts)。[Gemini Enterprise Agent Platform 提示詞最佳化工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-optimizer.md.txt) ([範例筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer_custom_metric.ipynb)) 也能提供協助。
- 如果您的應用程式受到 Dynamic Retrieval 與 Top-K [重大變更](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate#breaking-changes)的影響，請嘗試調整提示詞與 token 取樣參數。

### 5. 執行負載測試

如果您的應用程式需要一定的最低輸送量，請進行負載測試，確保最新版應用程式符合您的輸送量需求。

負載測試必須在線上評估前進行，因為線上評估涉及將模型暴露於即時流量中。請使用您現有的負載測試工具與儀器進行此步驟。

如果您的應用程式已符合輸送量需求，請考慮使用
[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。
您需要額外的短期 Provisioned Throughput 來涵蓋負載測試，同時您目前的 Provisioned Throughput 訂單處理正式環境流量。

### 6. (選用) 執行線上評估

只有當離線評估顯示 Gemini 輸出品質很高，*且*您的應用程式需要線上評估時，才轉至線上評估。

線上評估是一種特定類型的線上測試。請盡量使用貴組織現有的線上評估工具與方法。例如：

- 如果貴組織經常進行 [A/B
  測試](https://en.wikipedia.org/wiki/A%2FB_testing)，請進行一次，以比較應用程式目前版本與最新版 Gemini 版本。
- 如果貴組織經常使用[金絲雀部署](https://en.wikipedia.org/wiki/Feature_toggle#Canary_release)，請將其與最新版模型搭配使用，並衡量使用者行為的變化。

您也可以透過為應用程式加入新的意見回饋與衡量功能來進行線上評估。不同的應用程式需要不同的意見回饋方法。例如：

- 在模型輸出旁加入按讚與倒讚按鈕，並比較舊版模型與最新版 Gemini 模型之間的比率。
- 向使用者並排顯示舊版模型與最新版模型的輸出，並請他們選出最喜歡的。
- 追蹤使用者覆寫或手動調整舊版模型與最新版模型輸出的頻率。

這些意見回饋方法通常需要讓最新版 Gemini 版本與現有版本並行執行。這種平行部署有時稱為「影子模式」或「藍綠部署」。

如果線上評估結果與離線評估結果差異很大，表示您的離線評估未擷取即時環境或使用者體驗的關鍵面向。請運用線上評估的發現，建立涵蓋該落差的新離線評估，然後返回步驟 3。

如果您使用 Provisioned Throughput，您可能需要[購買額外的短期 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#pt-weekly-term)，以便在線上評估期間持續符合使用者的輸送量需求。

### 7. 部署至正式環境

一旦評估顯示最新版 Gemini 模型的成效與舊版模型相當或更佳，請以新版本取代現有的應用程式版本。請遵循貴組織的正式環境發布標準程序。

如果您使用 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt#provisioned-throughput)，請將 Provisioned Throughput 訂單變更為您選定的 Gemini 模型。如果您要逐步發布應用程式，請使用短期
Provisioned Throughput 來滿足兩個不同
Gemini 模型的輸送量需求。

## Gemini 3.x 的參數更新與最佳做法

下列內容適用於所有 Gemini 3.x 模型，包括 3.5 Flash。它們隨 Gemini 3 推出，此處列出作為提醒。

### 取樣參數 (已淘汰)

所有 Gemini 3.x 模型都不再建議使用 `temperature`、`top_p` 與 `top_k`。模型會自行管理取樣，以獲得最佳結果。**請從所有請求中移除這些參數。**

為了最大化確定性，我們建議定義一組系統指示，其中包含針對您特定用途的明確規則。

### `thinking_budget` (已淘汰)

原始數值參數 `thinking_budget` 在所有 Gemini 3.x 模型中都不再建議使用，且在 Gemini 4 模型上會傳回 HTTP `400` 驗證錯誤。請改用 `thinking_level` 字串列舉。

### 函式呼叫：嚴格的回應對應

API 尚未因此出錯，但不對應的回應會導致模型在大多數情況下傳回 `finish_reason: STOP` 的空白回應。請一律遵循下列慣例：

- **Include `id`**：每個 `FunctionResponse` 都必須包含對應 `FunctionCall` 的 `id`。
- **Match `name`**：回應中的 `name` 必須與呼叫中的 `name` 相符。
- **Match counts**：收到的每個 `FunctionCall` 都要恰好傳回一個 `FunctionResponse`。

### 多型態函式回應

回應函式呼叫時，若要提供多型態內容 (例如圖片)，請將內容納入函式回應部分*內*，而非放在外面。這可避免思考外洩等意外的模型行為。

### 函式回應附帶的行內指示

如果您需要隨函式回應一併提供平台指示，請將它們附加在函式回應文字的末尾，以兩個換行字元分隔，而非作為獨立的部分。

### 減少不必要的工具呼叫

如果您遇到工具呼叫過度使用的情況：
1. **降低思考等級** (`medium`、`low` 或 `minimal`)。
2. **加入系統指示**以限制工具使用 (例如 `"You have a
limited action budget of <n> tool calls. Use them efficiently."`)。

## 遷移檢查清單

遷移自先前模型版本時，請使用下列檢查清單作為快速參考：

### 從 Gemini 3.8 Flash 與更早的 Gemini 3 Flash 模型遷移至 Gemini 4 Neon 或 Gemini 4 Hydrogen

如要從 Gemini 3.8 Flash 或更早的 Gemini 3 Flash 模型遷移，請完成下列步驟：

- 更新模型名稱：將 `gemini-3.8-flash` 改為 `gemini-4-neon` 或 `gemini-4-hydrogen`（或針對透過 [Fairwind Program](https://deepmind.google/fairwind-program/) 核准的網路安全工作負載，使用 `gemini-4-neon-cyber-permissive`），並升級 Google Gen AI SDK（Python 需 `google-genai >= 2.34.0`，JavaScript/TypeScript 需 `@google/genai >= 2.32.0`）。

- 考量統一的 1,048,576-token 輸入與輸出上限（其中輸出包括思考、函式呼叫與最終回應），以及 65,536-token 的單段輸出上限。如需在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 或 `GenerateContent`（`v1beta1`）上單回合輸出多達 1,048,576 個 token，請將 `max_output_tokens` 設為大於 65,536，以便 SDK 自動接續。您也可以在 Interactions API 上使用 `background=true`，或在自訂迴圈中傳遞 `continuation_token`；請參閱[developer's guide to Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon.md.txt#long-decodes)或[developer's guide to Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt#long-decodes)。

- 以設為 `LOW`、`MEDIUM`、`HIGH`（`gemini-4-neon`、`gemini-4-neon-cyber-permissive` 與 `gemini-4-hydrogen` 的預設值）或 `XHIGH` 的 `thinking_level`，取代 `thinking_budget` 與 `thinking_level="MINIMAL"`（兩者都會傳回 HTTP `400` 錯誤）。

- 移除明確的 `cached_content` 呼叫；將靜態提示詞前綴（4,096 個 token 或以上）放在提示詞開頭，以便自動進行隱含快取。

- 在所有先前的回合中保留 `thought_signature`（包括 `functionCall` 與最終 `text` 部分），而非在回合之間移除簽章，且在平行工具呼叫中，只將其保留在第一個 `functionCall` 部分上。

- 移除 `temperature`、`top_p`、`top_k`、`frequency_penalty`、`presence_penalty`、`candidate_count`（大於 `1` 的值），以及預先填入的 `model` 回合。

- 如需完整詳細資訊，請參閱 [Migrate from Gemini 3 models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4.md.txt#migrate)、[developer's guide to Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon.md.txt#migration-guide) 與 [developer's guide to Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt#migration-guide)。

### 從 Gemini 3.1 Pro Preview 遷移至 Gemini 4 Neon、Gemini 4 Carbon 或 Gemini 4 Argon

如要從 Gemini 3.1 Pro Preview 遷移，請完成下列步驟：

- 更新模型名稱：將 `gemini-3.1-pro-preview` 改為 `gemini-4-neon`、`gemini-4-carbon` 或 `gemini-4-argon`（或針對透過 [Fairwind Program](https://deepmind.google/fairwind-program/) 核准的網路安全工作負載，使用 `gemini-4-neon-cyber-permissive`、`gemini-4-carbon-cyber-permissive` 或 `gemini-4-argon-cyber-permissive`），並升級至最新版 Google Gen AI SDK（Python 需 `google-genai >= 2.34.0`，JavaScript/TypeScript 需 `@google/genai >= 2.32.0`）。

- 考量統一的 1,048,576-token 輸入與輸出上限（其中輸出包括思考、函式呼叫與最終回應），以及 65,536-token 的單次請求輸出上限（Gemini 4 Carbon 與 Gemini 4 Argon 的非串流 token 為 32,768 個）。如需在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 或 `GenerateContent`（`v1beta1`）上單回合輸出多達 1,048,576 個 token，請將 `max_output_tokens` 設為大於 65,536，以便 SDK 自動接續。您也可以在 Interactions API 上使用 `background=true`，或在自訂迴圈中傳遞 `continuation_token`；請參閱[developer's guide to Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon.md.txt#long-decodes)或[developer's guide to Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-carbon.md.txt#long-decodes)。

- 以設為 `LOW`、`MEDIUM`（`gemini-4-carbon` 與 `gemini-4-argon` 的預設值）、`HIGH`（`gemini-4-neon`、`gemini-4-neon-cyber-permissive`、`gemini-4-carbon-cyber-permissive` 與 `gemini-4-argon-cyber-permissive` 的預設值）或 `XHIGH`（`gemini-4-neon` 與 `gemini-4-neon-cyber-permissive` 支援）的 `thinking_level`，取代 `thinking_budget` 與 `thinking_level="MINIMAL"`（兩者都會傳回 HTTP `400` 錯誤）。

- 移除明確的 `cached_content` 呼叫；將靜態提示詞前綴（4,096 個 token 或以上）放在提示詞開頭，以便自動進行隱含快取。

- 在所有先前的回合中保留 `thought_signature`（包括 `functionCall` 與最終 `text` 部分），而非在回合之間移除簽章，且在平行工具呼叫中，只將其保留在第一個 `functionCall` 部分上。

- 移除 `temperature`、`top_p`、`top_k`、`frequency_penalty`、`presence_penalty`、`candidate_count`（大於 `1` 的值），以及預先填入的 `model` 回合。

- 如需完整詳細資訊，請參閱 [Migrate from Gemini 3 models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4.md.txt#migrate)、[developer's guide to Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon.md.txt#migration-guide)、[developer's guide to Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-carbon.md.txt#migration-guide) 與 [developer's guide to Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon.md.txt#migration-guide)。

### 從 Gemini 3 Flash Preview 遷移

- 更新模型名稱：`gemini-3-flash-preview` → `gemini-3.5-flash`。
- 檢視定價。3.5 Flash 比 Gemini 3 Flash Preview 更貴。
- 從您的設定中移除 `temperature`、`top_p`、`top_k`。
- 以 `thinking_level` 取代 `thinking_budget`。
- 測試您的提示詞。預設投入程度已從 `high` → `medium` 變更。
- 思考保留現在預設開啟。推理背景內容會在回合之間延續。
- 透過調整思考等級或加入系統指示，減少不必要的工具呼叫。
- **Mitigate sycophancy**：如果 `gemini-3.5-flash` 開始出現諂媚跡象，您可以嘗試透過其系統指示加入下列內容來減輕這種行為：`- Keep your responses concise.
  - Provide a summary of your work when you end your turn. Ground your response in the work you did. Keep your tone professional and avoid overconfident language, bragging, or overclaiming success.
  - AVOID using superlatives such as "perfectly", "flawlessly", "100% correct", "Summary of Accomplishments" etc. to summarize your work for the user. Be humble.
  - AVOID over-the-top politeness or complimenting the user excessively.
  - Format your responses in github-style markdown.`

### 從 Gemini 2.5 遷移

- 測試 PDF 與文件工作負載。PDF 的 token 消耗量可能會增加。
- 簡化提示詞。嘗試以 `thinking_level: "medium"` 或 `"high"` 搭配更簡單的提示詞，而非複雜的思維鏈提示詞。
- 善用合併的工具使用 (Search、URL context、code execution、functions)。
- 將多型態內容移至函式回應部分內。
- 將行內指示附加至函式回應文字。

## 改善模型成效

遷移時，請運用這些訣竅，從您選定的 Gemini 模型獲得最佳成效：

- 對於所有 Gemini 3 模型，取樣參數 (`temperature`、`top_p` 與 `top_k`) 已淘汰。模型會自行管理取樣，以獲得最佳結果。Google 建議從所有請求中移除這些參數。
- 檢查您的[系統指示](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions)、[提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt)與[少樣本學習範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/few-shot-examples)是否有任何不一致、矛盾或不相關的指示與範例。
- 測試更強大的模型。例如，如果您評估的是 Gemini Flash-Lite 模型，請改試 Flash 或 Pro 模型。
- 檢視自動化評估結果，確保其與人類判斷相符，特別是使用[評審模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluate-judge-model)的結果。請確保評審模型的指示清楚、一致且明確。
- 如要改善評審模型的指示，請以多位獨立工作的人員測試這些指示。如果不同人員對指示的解讀不同並給出不同判斷，表示您的評審模型指示不夠清楚。
- [微調模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune-models)。
- 檢查評估輸出中顯示特定失敗類型的模式。依模型、類型或類別將失敗分組，可提供更有針對性的評估資料，讓您更容易調整提示詞以修正這些錯誤。
- 確保您獨立評估不同的生成式 AI 元件。
- 嘗試調整 [token 取樣參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters#token-sampling-parameters)。

## 取得協助

如果您需要協助，Google Cloud 提供支援方案以滿足您的需求，例如全天候涵蓋、電話支援，以及技術支援經理的協助。如需詳細資訊，請參閱 [Google Cloud Support](https://docs.cloud.google.com/support)。

## 後續步驟

Guide

### [Get started with Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt)


Learn the basics of using the Google Gen AI SDK to send queries to Gemini models with Agent Platform.

Overview

### [Google models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)


List of Google models available in Agent Platform, such as Gemini, Gemma, and Veo.

Overview

### [Partner models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt)


List of models developed by Google partners available in Agent Platform, such as Claude and Mistral.

Overview

### [Open models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/choose-serving-option.md.txt)


Overview of how to use open models such as Gemma, Llama, DeepSeek, and more in Agent Platform.

Resource

### [Frequently asked questions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/resources/faq.md.txt)


Frequently asked questions about using Gemini with Agent Platform.
