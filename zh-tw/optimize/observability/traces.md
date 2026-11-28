---
title: "追蹤記錄"
original_title: "Traces"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/traces"
lastmod: "2026-11-20T00:25:30+00:00"
---

## 開始之前

查看代理程式追蹤記錄之前，您必須符合下列需求：

- **Enable APIs**：確認您的 Google Cloud 專案已啟用下列 API：
  - Cloud Trace API
  - Cloud Logging API
  - Telemetry API
- **Configure agent tracing**：您的代理程式必須設定為將追蹤資料傳送到 Google Cloud。不同代理程式類型啟用追蹤的說明，請參閱 [設定追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt)。
- **Configure permissions**：如要查看追蹤記錄與記錄檔，您需要提供所需權限的 IAM 角色，例如 **Cloud Trace User** (`roles/cloudtrace.user`) 與 **Logs Viewer** (`roles/logging.viewer`) 角色。如需更多資訊，請參閱 [Cloud Trace 存取控制](https://docs.cloud.google.com/trace/docs/iam.md.txt) 與 [Cloud Logging 存取控制](https://docs.cloud.google.com/logging/docs/access-control.md.txt)。

分散式追蹤是一種診斷技術，可追蹤單一
請求在您的架構中穿越各種分散式服務與元件時的進展。由於生成式 AI 代理程式採用非確定性
推理迴圈，動態選擇工具與執行路徑，傳統的
時間點指標往往不足以用於偵錯。追蹤記錄對
代理程式可觀測性至關重要，因為它們提供這些不可預測互動的完整、依序時間軸，讓您能確切瞭解代理程式為何做出
特定決策。

## 探索追蹤記錄

如要存取代理程式的詳細執行資料：

1. 在 Google Cloud 主控台中，前往 **Agent Platform \> Agent Registry** 頁面。


   [前往 Agent Registry](https://console.cloud.google.com/agent-platform/agent-registry/agents)

   <br />

2. 選取您的特定代理程式。

3. 按一下 **Traces** 分頁。

此介面讓您檢查代理程式的逐步執行詳細資訊。**trace** 是代理程式行為的事實、不可變記錄，
包括模型輸入、回應與工具呼叫。追蹤檢視包括
其 span 的有向無環圖 (DAG)、輸入與輸出，以及中繼資料
屬性。

Traces 分頁提供三種不同的檢視，讓您探索遙測資料：

- **Session view：** 依個別使用者工作階段將執行分組，讓您分析多輪對話與代理程式隨時間的行為。
- **Trace view：** 著重於個別的端對端請求追蹤，代表單一執行路徑。
- **Span view：** 提供在追蹤記錄中執行的個別作業 (span) 的精細清單，例如特定的基礎模型呼叫、API 請求或外部工具執行。

### 單一追蹤檢視（工作階段脈絡）

當您從 **Session view** 選取特定工作階段時，Details 窗格
會開啟，左側清單面板會顯示該多輪工作階段中包含的所有個別追蹤記錄。主要面板彙總整個
工作階段的脈絡，顯示已格式化的輸入與助理訊息，
以及整體工作階段指標，例如持續時間、GenAI token 總數與
持續評估分數。

### 單一追蹤檢視（直接追蹤或 span 脈絡）

或者，若您從 **Trace view** 選取特定追蹤記錄，或從 **Span view** 選取
不同的 span，Details 窗格會直接開啟到該
特定執行。由於您查看的是單一作業，而非
已分組的工作階段，左側清單面板會隱藏，讓您能立即、專注地檢查該作業的特定延遲、屬性與
潛在錯誤。

## 資料儲存與存取控制

為了維護安全與法規遵循，Gemini Enterprise Agent Platform 將運作
中繼資料與實際對話內容區隔開來：

- **Execution Metrics \& Attributes：** 標準遙測（例如延遲、狀態碼與結構化中繼資料）直接儲存在追蹤 span 中。
- **Prompts \& Responses：** 可能敏感的資料，例如使用者提示詞與模型回應，不會儲存在 span 中。相反地，視貴組織的設定而定，它們會路由到 Cloud Storage（建議）或 Cloud Logging。建議使用 Cloud Storage，因為它支援大型與多模態酬載且不會截斷，並提供精細的生命週期管理。Cloud Logging 支援基本文字酬載，但有大小限制。這種區隔讓管理員能對敏感對話資料實施精細的 Identity and Access Management (IAM) 控制。

Gemini Enterprise Agent Platform UI 會自動瞭解您的追蹤 span 與這些安全儲存的提示詞及回應記錄檔之間的底層關聯
。當
您開啟追蹤詳細檢視時，平台會無縫地將這些資料重新
拼湊在一起，呈現代理程式行為的統一檢視，同時不
損害您的資料治理規則。

如需設定對話資料儲存目的地的更多資訊，
請參閱 [收集並查看多模態提示詞與回應](https://docs.cloud.google.com/stackdriver/docs/instrumentation/collect-view-multimodal-prompts-responses.md.txt)。

## 後續步驟

- 進一步瞭解 Gemini Enterprise Agent Platform 中的 [可觀測性功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt)。
- 以拓撲圖 [查看代理程式關係](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology.md.txt)。
- [評估您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)。
