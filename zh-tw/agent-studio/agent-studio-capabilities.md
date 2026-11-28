---
title: "Agent Studio 功能"
original_title: "Agent Studio Capabilities"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/agent-studio-capabilities"
lastmod: "2026-11-23T22:55:09+00:00"
---

Agent Studio 提供協作工作區，可用於探索模型、
完善系統指令並最佳化提示詞。透過用於
自然語言完善與並排比較的內建工具，您可以有效率地
建立原型並測試生成式 AI 解決方案。

本頁概述 Agent Studio 中實作的主要功能，
這些功能有助於將創新想法轉化為生成式 AI 解決方案，例如能為客戶
服務與支援、內容創作、醫療照護、金融服務及
軟體開發帶來效益的解決方案。

## 角色

您可以透過指派下列角色，控制使用者可透過
Agent Studio 存取哪些 Google Cloud 服務：

| 角色 | 說明 |
|---|---|
| Administrator | 負責 Google Cloud 設定，使用技術語言與代理程式互動，將 Agent Platform 與 Google Cloud 生態系統連結。 |
| Builder | 包括使用開發人員工具的 ML 開發人員與應用程式開發人員。代理程式使用開發人員專屬語言，範圍僅限於 Agent Platform。 |

## 功能與體驗

本節說明 Agent Studio 的功能。

### 導覽與 playground

Agent Studio 開啟時會進入提示詞工作區，您可以在此撰寫提示詞、調整
模型設定並比較回應。左側導覽提供
下列目的地：

| 目的地 | 說明 |
|---|---|
| New | 開啟新的 playground。可用 playground 請見下表。 |
| Agents (preview) | 您已設計的代理程式清單。您可以從這裡開啟現有代理程式或建立新代理程式。詳情請參閱[在 Agent Studio 中設計代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt)。 |
| App builder (preview) | 用於從說明產生 Web 應用程式，以及編輯與部署所產生程式碼的工作區。 |
| Gallery | 您可以開啟並執行的範例提示詞、應用程式與代理程式。可依工作、媒體類型或功能篩選範例。 |
| Documentation | 在新分頁中開啟 Agent Platform 文件。 |

> [!WARNING]
>
> **Preview**
>
>
> These features are
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

若要開始新工作，請按一下左側導覽中的 **New**，並選擇一個
playground。每個 playground 都針對一種模型輸出進行調整：

| Playground | 說明 |
|---|---|
| Chat | 多輪文字與多模態提示。支援完整的模型設定、接地選項與內建工具。 |
| Image | 圖片生成與編輯。詳情請參閱[生成圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt)。 |
| Video | 影片生成。詳情請參閱[影片生成總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/overview.md.txt)。 |
| Music | 音樂生成。詳情請參閱[音樂生成總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/music/overview.md.txt)。 |
| Speech | 語音生成與轉錄。詳情請參閱[文字轉語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt)與[語音轉文字](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/speech/speech-to-text.md.txt)。 |
| Live API | 低延遲、雙向的語音與影片互動。詳情請參閱 [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt)。 |

Image、Video、Music 與 Speech playground 合稱為
Agent Media Studio。

### 導入與管理

導入與管理功能讓您存取並設定您的
環境。

| 功能 | 說明 |
|---|---|
| Get API key | 您可以快速存取您的 API 金鑰。 |
| Getting started menu | 供新使用者使用的選單，包含正確啟用帳戶的步驟，包括嘗試提示詞、新增協作者，以及取得 API 金鑰。 |
| Settings menu | 設定選單，包含在舊版與最新版 UI 之間切換、將外觀變更為淺色或深色系統、產生與存取 API 金鑰，以及管理帳單等選項。 |

### Studio 探索與開發

Studio 探索與開發功能可強化開發人員工作流程。

| 功能 | 說明 |
|---|---|
| Interactive canvas view | 呈現待擷取成品以供開發的畫布，包含設定／預覽窗格與程式碼檢視。 |
| Minimap | 提示詞與回應標題的摘要歷史，可予以關閉。 |
| Slash commands | 在提示詞欄位中輸入 `/` 即可開啟指令選單。指令分組如下。**提示詞開發：** - **`/model [describe]`**：變更模型。 - **`/prompt [describe]`** ：改善您的提示詞。使用 `/prompt -generate DESCRIPTION` 可從意圖產生提示詞與系統指令，或使用 `/prompt -refine INSTRUCTIONS` 依您的回饋修訂目前的提示詞。 - **`/si`** ：最佳化系統指令。使用 `/si -optimize` 重寫目前的系統指令。**測試與部署：** - **`/compare`**：並排比較設定與指令。 - **`/evaluate [optional guideline]`**：取得上一個提示詞與回應的指標。 - **`/build [describe]`**：描述要建構的應用程式。**動作：** - **`/clear`**：清除目前的對話。 |
| Side-by-side comparison | 經過更新的模型、系統指令與提示詞比較功能，讓您可以同時比較多個提示詞與您的回應。 |
| Upload large files | 可上傳本機或 Cloud Storage 檔案，大小上限為 50 MB。 |
| Generate code files | 產生應用程式程式碼檔案的功能，產生的檔案隨後可在畫布窗格中存取。 |
| Download code files | 可將產生的程式碼檔案下載為 zip 檔案。 |
| Undo or Redo | 可針對模型設定與提示詞變更等操作進行復原或重做。 |
| Gallery | 範例提示詞、應用程式與代理程式的圖庫。可依工作、媒體類型或功能篩選範例。 |

### 提示詞設定

提示詞旁的 **Model settings** 面板控制模型
產生回應的方式。可用設定取決於模型與
您使用的 playground。

| 設定 | 說明 |
|---|---|
| Thinking level | 模型在回應前進行的推理程度。詳情請參閱[思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)。 |
| Output format | 回應的 MIME 類型，讓您可以請求 JSON 等結構化輸出。詳情請參閱[控制產生的輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt)。 |
| Grounding with Google | 以 Google Search 結果為回應接地。按一下 **Customize** 即可設定搜尋行為。詳情請參閱[使用 Google Search 接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt)。 |
| Grounding with partners | 以合作夥伴資料來源（例如 [Elasticsearch](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-elasticsearch.md.txt)）為回應接地。 |
| Grounding with your data | 使用 [Agent Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search.md.txt) 或 [Gemini Enterprise Agent Platform 上的 RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)，以您自己的企業資料為回應接地。 |
| Function calling | 讓模型呼叫您宣告的函式。詳情請參閱[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)。 |
| Code execution | 讓模型產生並執行程式碼來回答提示詞。 |
| URL context | 讓模型擷取並分析提示詞中出現的 URL。 |
| Safety filter settings | 控制哪些回應會被封鎖的門檻。詳情請參閱[設定安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt)。 |
| Output token limit | 模型在回應中可產生的 token 數量上限。 |
| Stop sequences | 模型產生這些字串時即停止生成的字串。 |
| Seed | 固定的種子值，讓使用相同提示詞與設定的請求所產生的回應更具可重現性。 |
| Stream model responses | 在回應產生時逐步傳回，而非等待完整回應。 |
| Region | 處理請求的區域。可用區域取決於您選取的模型。 |

### 內建工具與功能

本節列出 Agent Studio 內的內建工具與功能，
這些工具可將開發人員的
大部分工作自動化。Agent Studio 與 Google Cloud 整合，提供
毫不費力、協作且具代理程式特性的體驗。

| 功能 | 說明 |
|---|---|
| Natural language refinement | 在提示詞完善方面，您可以使用自然語言描述希望如何變更提示詞，系統便會自動為您最佳化提示詞。 |
| Optimize system instruction | 您可以使用一鍵功能，要求 Gemini 根據提示詞自動最佳化系統指令。 |
| Refine prompt response | 您可以使用 `/prompt` 指令提供回饋，並建立格式完善的修訂版提示詞。 |
| Help-me-write tool | 您可以使用 `/prompt` 指令與所述意圖，建立格式完善的提示詞與系統指令，並推薦模型。 |
| Convert to agent (preview) | 將您正在處理的提示詞轉換為代理程式。在 **Build with code** 選單中，按一下 **Convert to agent**。模型、系統指令、提示詞與提示詞變數會移轉到新代理程式，您隨後即可設計並部署該代理程式。詳情請參閱[在 Agent Studio 中設計代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt)。轉換前，提示詞或系統指令必須為非空白。此功能不適用於未登入的使用者，或沒有已啟用帳單之專案的使用者。 |

## 後續步驟

總覽

### [建構總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)


瞭解如何在 Google Agent Platform 中建構代理程式。

快速入門

### [Agent Studio 快速入門：向 Gemini 傳送文字提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart.md.txt)


瞭解如何使用 Agent Studio 向 Gemini 傳送文字提示詞。

指南

### [將提示詞部署為 Web 應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt.md.txt)


依照指南，從 Agent Studio 將您的提示詞部署為 Web 應用程式。
