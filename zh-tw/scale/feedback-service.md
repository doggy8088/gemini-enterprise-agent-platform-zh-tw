---
title: "意見回饋服務"
original_title: "Feedback Service"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Gemini Enterprise Agent Platform 意見回饋服務可讓您收集並分析使用者與代理程式互動時提供的意見回饋。它提供必要的基礎架構，讓您無須自行維護意見回饋資料庫。此服務會儲存使用者的反應，並將其連結至對應的對話事件時間軸。

您可以直接整合 Feedback service API 或使用 SDK，開始向最終使用者收集代理程式的意見回饋。API 與 SDK 可讓您使用標準的 CRUDL（建立、擷取、更新、刪除與列出）作業管理意見回饋項目，並透過 `FeedbackContext` 資源為意見回饋項目附加額外的對話詳情。

如需更多資訊，請參閱
[使用 Python SDK 或 REST API 管理意見回饋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service/manage-with-sdk-or-api.md.txt)
或
[在主控台中查看意見回饋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service/view-with-ui.md.txt)。

## 核心概念

- **意見回饋項目：** 追蹤最終使用者提供的單筆質性資料。每個項目會記錄二元情感、特定的意見回饋標籤，以及選填的自由格式文字。
- **意見回饋類型：** 最終使用者給出的二元情感，以 ` thumbs_up` 與 ` thumbs_down` 表示。
- **工作階段 ID (`session_id`) 與事件 ID
  (`event_id`)：** 將意見回饋連結至特定對話輪次或事件的必填欄位。
- **意見回饋脈絡：** 附加在意見回饋項目上的選填資源，用來儲存逐字稿或對話記錄，即使原始工作階段遭到刪除，也能保留脈絡。此資源可儲存整段對話，或使用者選取的訊息，視您選擇納入的內容而定。
- **意見回饋標籤：** 用來指出作業問題或成功結果性質的分類。
  - 正面意見回饋標籤（通常搭配 `
    thumbs_up` 使用）包括：
    - `accurate`
    - `complete`
    - `helpful`
    - `on_topic`
    - `fast`
    - `safe`
    - `factual`
    - `tool_success`
  - 負面意見回饋標籤（通常搭配 `
    thumbs_down` 使用）包括：
    - `inaccurate`
    - `incomplete`
    - `unhelpful`
    - `off_topic`
    - `too_slow`
    - `unsafe`
    - `hallucination`
    - `tool_error`

## 開始之前

如要使用意見回饋服務，請確認您具備下列條件：

- 現有的 Agent Runtime 執行個體。如需更多資訊，請參閱 [開發 Agent Development Kit (ADK) 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent.md.txt)。
- 選填：如要在主控台中於追蹤事件旁查看意見回饋項目，請確認您的 Agent Runtime 執行個體已啟用[追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt)功能。

### 取得必要角色


如要取得使用意見回饋服務所需的權限，

請管理員在您的專案上授予您
下列 IAM 角色：

- 全部：[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`)


如需更多授予角色的資訊，請參閱[管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得必要權限。

如果您是從 Google Cloud 向意見回饋服務發出請求，
請確認您的服務帳戶具備必要權限。使用者代管的
服務帳戶必須具備
[Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)
權限，才能與意見回饋服務互動。

[Reasoning Engine Service Agent](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.reasoningEngineServiceAgent)
已具備管理
意見回饋所需的權限，因此從 Agent Runtime 發出的外送請求應已具備
存取意見回饋服務的權限。

## 後續步驟

- [使用 Python SDK 或 REST API 管理意見回饋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service/manage-with-sdk-or-api.md.txt)
- [在 Google Cloud 主控台中查看意見回饋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service/view-with-ui.md.txt)
