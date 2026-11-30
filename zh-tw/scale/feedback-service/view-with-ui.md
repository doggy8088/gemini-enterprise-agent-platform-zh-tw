---
title: "在主控台中查看意見回饋"
original_title: "View with UI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service/view-with-ui"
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

本頁說明如何在 Google Cloud 主控台中查看收到的最終使用者意見回饋。

## 開始之前

如要在 Google Cloud 主控台中查看意見回饋項目，請確認下列事項：

- 您的 Agent Runtime 執行個體已啟用[追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt)功能。
- 您的代理程式已設定為使用 OpenTelemetry (OTel) 產生追蹤 span 並處理追蹤脈絡傳播。主控台 UI 會使用 OpenTelemetry 產生的 span 屬性 `gcp.vertex.agent.event_id`，將意見回饋項目對應至追蹤記錄。

## 查看意見回饋

意見回饋服務已整合至 Google Cloud 主控台的 **Traces** 分頁。在 **Traces** 分頁中，您可以在 **Sessions view** 與 **Traces view** 兩個分頁裡，查看並篩選附有意見回饋的追蹤記錄。

如要查看代理程式的意見回饋項目：

1. 在 Google Cloud 主控台中，前往 **Agent Platform \> Agents** 頁面。
2. 在左側導覽選單中，選取 **Deployments**。
3. 選取您的代理程式。


   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   <br />

   所選專案底下的 Agent Engine 執行個體會出現在清單中。您可以使用 **Filter** 欄位，依指定的欄篩選清單。
4. 按一下您的 Agent Engine 執行個體名稱。

5. 按一下 **Traces** 分頁。使用 **Sessions view** 或 **Traces view**
   找出附有意見回饋的追蹤記錄：

   - **Sessions view** ：
     1. 依 **Feedback** 欄篩選工作階段清單。
     2. 按一下要查看的工作階段，顯示其追蹤記錄清單。
     3. 選取顯示意見回饋圖示徽章的追蹤 ID。
   - **Traces view** ：
     1. 按一下 **Traces view** 分頁。
     2. 依 **Feedback** 欄篩選追蹤記錄清單。
     3. 選取顯示意見回饋圖示徽章的追蹤 ID。
6. 在追蹤詳情窗格中，按一下 **Feedback** 分頁，查看意見回饋
   詳情，例如意見回饋類型、留言、標籤、ID 與建立時間。

### UI 限制

- **事件 ID 要求**：UI 僅支援追蹤與對應使用 OpenTelemetry 產生的 UUID (`gcp.vertex.agent.event_id`)（從追蹤 span 中擷取）的意見回饋項目。
- **重複提交**：如果以相同的 `session_id` 與 `event_id` 組合提交多筆意見回饋項目，主控台 UI 只會顯示最後收到的意見回饋項目。

## Cloud Trace 整合

當使用者提交意見回饋時，意見回饋服務會將遙測 span 匯出至
Cloud Trace。如要在推理引擎執行事件旁找出使用者意見回饋，請依這些匯出 span 的屬性搜尋並篩選。如需如何尋找與查看這些追蹤記錄的詳情，請參閱[設定
追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing#view-traces)指南。

由於追蹤記錄不可變，刪除或更新意見回饋項目不會
影響先前匯出的追蹤記錄。

每筆意見回饋遙測追蹤記錄都包含一個名為
`gcp.vertex.agent.feedback` 的 span，並具有下列資源與 span 屬性：

| Attribute | Attribute type | Description |
|---|---|---|
| `gcp.project_id` | Resource | Google Cloud 主控台專案的專案 ID。 |
| `cloud.resource.id` | Resource | 推理引擎執行個體的 ID。 |
| `gcp.vertex.agent.feedback.type` | Span | 意見回饋類型 (`THUMBS_UP`、`THUMBS_DOWN` 或 `FEEDBACK_TYPE_UNSPECIFIED`)。 |
| `gen_ai.conversation_id` | Span | 與互動相關聯的工作階段 ID。 |
| `gcp.vertex.agent.event_id` | Span | 與特定對話輪次相關聯的事件 ID。 |
| `gcp.vertex.agent.feedback.entry.name` | Span | 已建立意見回饋項目的資源路徑。 |
| `gcp.vertex.agent.feedback.labels` | Span | 選填。意見回饋標籤清單。 |

## 後續步驟

- [使用 Python SDK 或 REST
  API 管理意見回饋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service/manage-with-sdk-or-api)
- [設定追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt)
