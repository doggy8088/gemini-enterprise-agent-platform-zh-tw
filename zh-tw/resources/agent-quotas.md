---
title: "代理程式配額"
original_title: "Agent Quotas"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas"
lastmod: "2026-12-04T00:47:48+00:00"
---

Gemini Enterprise Agent Platform 使用配額與系統限制，以維持公平的資源
分配、防止服務過載，並協助您管理資源用量。

配額與系統限制相似，但有下列差異：

- *配額*有預設值，但您通常可以申請調整。
- *系統限制*是固定值，無法變更。

Google Cloud 使用配額來協助維持公平性，並減少
資源用量與可用性出現尖峰的情況。配額會限制您的
Google Cloud 專案可使用多少 Google Cloud 資源。配額
適用於多種資源類型，包括硬體、軟體與網路
元件。例如，配額可以限制對某項服務的 API 呼叫次數、
您的專案同時使用的負載平衡器數量，或
您可以建立的專案數量。配額能防止服務過載，保護
Google Cloud 使用者社群。配額也能
協助您管理自己的 Google Cloud 資源。

Cloud Quotas 系統會執行下列工作：

- 監控您對 Google Cloud 產品與服務的用量
- 限制您對這些資源的用量
- 提供[申請變更配額值](https://docs.cloud.google.com/docs/quotas/help/request_increase)與[自動調整配額](https://docs.cloud.google.com/docs/quotas/quota-adjuster.md.txt)的方式

在大多數情況下，當您嘗試使用的資源超過其配額
允許的量時，系統會封鎖對該資源的存取，而您正在嘗試
執行的作業也會失敗。

配額通常在 Google Cloud 專案
層級套用。您在某個專案中使用某項資源，不會影響
您在另一個專案中的可用配額。在同一個 Google Cloud 專案內，配額
會在所有應用程式與 IP 位址之間共用。


如需詳細資訊，請參閱
[Cloud Quotas 總覽](https://docs.cloud.google.com/docs/quotas/overview.md.txt)。

## 配額

下列配額適用於在 Agent Platform 上部署的代理程式，針對
每個區域中的指定專案：

| 說明 | 配額 | 指標 |
|---|---|---|
| 每分鐘建立、刪除或更新 Agent Platform 資源 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_write_requests` |
| 每分鐘建立、刪除或更新 Agent Platform 非區域（全域或多區域）資源 | 10 | `aiplatform.googleapis.com/non_regional_reasoning_engine_service_write_requests` |
| 每分鐘建立、刪除或更新 Agent Platform 工作階段 | 500 | `aiplatform.googleapis.com/session_write_requests` |
| 每分鐘 `Query` 或 `StreamQuery` Agent Platform | 90 | `aiplatform.googleapis.com/reasoning_engine_service_query_requests` |
| 每分鐘將事件附加至 Agent Platform 工作階段 | 1000 | `aiplatform.googleapis.com/session_event_append_requests` |
| 每分鐘建立、刪除或更新 Agent Platform 非區域（全域或多區域）工作階段 | 500 | `aiplatform.googleapis.com/non_regional_session_write_requests` |
| 每分鐘將事件附加至 Agent Platform 非區域（全域或多區域）工作階段 | 1000 | `aiplatform.googleapis.com/non_regional_session_event_append_requests` |
| Agent Platform 資源數量上限 | 100 | `aiplatform.googleapis.com/reasoning_engine_service_entities` |
| Agent Platform 非區域（全域或多區域）資源數量上限 | 100 | `aiplatform.googleapis.com/non_regional_reasoning_engine_service_entities` |
| 每分鐘建立、刪除或更新 Agent Platform 記憶體資源 | 100 | `aiplatform.googleapis.com/memory_bank_write_requests` |
| 每分鐘從 Agent Platform Memory Bank 取得、列出或擷取 | 300 | `aiplatform.googleapis.com/memory_bank_read_requests` |
| 每分鐘建立、刪除或更新 Agent Platform 非區域（全域或多區域）記憶體資源 | 100 | `aiplatform.googleapis.com/non_regional_memory_bank_write_requests` |
| 每分鐘從非區域（全域或多區域）Agent Platform Memory Bank 取得、列出或擷取 | 300 | `aiplatform.googleapis.com/non_regional_memory_bank_read_requests` |
| 每分鐘沙箱環境（Code Execution）執行請求 | 1000 | `aiplatform.googleapis.com/sandbox_environment_execute_requests` |
| 每個區域的沙箱環境（Code Execution）實體 | 1000 | `aiplatform.googleapis.com/sandbox_environment_entities` |
| 每分鐘沙箱環境（Code Execution）寫入請求 | 500 | `aiplatform.googleapis.com/sandbox_environment_write_requests` |
| 每分鐘 A2A Agent 發布請求，例如 `sendMessage` 與 `cancelTask` | 60 | `aiplatform.googleapis.com/a2a_agent_post_requests` |
| 每分鐘 A2A Agent 取得請求，例如 `getTask` 與 `getCard` | 600 | `aiplatform.googleapis.com/a2a_agent_get_requests` |
| 每分鐘使用 `BidiStreamQuery` API 的並行即時雙向連線 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_concurrent_query_requests` |
| 每個專案每個區域的修訂版本數量上限 | 6,000 | `aiplatform.googleapis.com/agent_engine_revisions_per_project_per_region` |
| 每個代理程式的修訂版本數量上限 | 950 | `aiplatform.googleapis.com/agent_engine_revisions_per_agent` |

> [!NOTE]
> **注意：** 每個代理程式的修訂版本數量上限（`aiplatform.googleapis.com/agent_engine_revisions_per_agent`）是以內部系統限制的方式強制執行，不會顯示在 Google Cloud 主控台的配額頁面上。修訂版本配額無法調整。不過，Agent Platform 預設會自動清理較舊的修訂版本，協助您維持在這些限制之內。如需詳細資訊，請參閱[自動垃圾收集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#garbage-collection)。

### 生產負載的配額管理

隨著您的流量擴大，您可能需要申請提高特定的
Agent Platform API 配額，以避免 `429 Resource Exhausted` 錯誤。您可以
主動[設定您的
執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#customized-resource-controls)
並[提高您的配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas.md.txt#request-quota-adjustment)，讓您的
Agent Runtime 執行個體在生產負載下保持回應迅速、可擴充且可靠。

如需如何最佳化與擴充 Agent Runtime 效能的資訊，
請參閱[最佳化與擴充 Agent Runtime
效能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/optimize-and-scale)。

請使用下列步驟估算您的尖峰配額需求：

1. 定義您的變數：

   - **`U`**：尖峰同時使用者人數（例如 250）。

   - **`X`**：每位使用者每分鐘的平均請求數（例如 2）。

   - **`Y`**：每個請求產生的平均工作階段事件數（例如 12，適用於涉及多次工具呼叫的複雜鏈）。

2. 計算您的尖峰負載：

   - 計算您的每分鐘尖峰查詢數（QPM）：U \* X

   - 計算您的每分鐘尖峰工作階段事件數：尖峰 QPM \* Y

3. 申請附帶緩衝的配額：申請提高配額時，請在計算出的尖峰值之上加上緩衝（例如 50%），以因應意料之外的尖峰。

下表使用範例變數 `peak concurrent users=250`、
`average requests per user per minute=2` 與 `average session events generated
per request=12`，顯示 Agent Platform 關鍵效能相關配額的計算：

| 配額名稱 | 配額說明 | 基礎計算（尖峰） | 建議值（附 50% 緩衝） |
|---|---|---|---|
| Query Agent Engine per minute (`aiplatform.googleapis.com/reasoning_engine_service_query_requests`) | 您的代理程式每分鐘可接收的 `query` 或 `stream_query` 呼叫總數。 | `250 users * 2 req/min = 500 QPM` | `500 * 1.5 =` **`750`** |
| Append session events per minute (`aiplatform.googleapis.com/session_event_append_requests`) | 所有進行中工作階段內的回合或事件數量。單一查詢可以在鏈中產生多個工作階段事件，例如：1. Call LLM. 2. LLM response: use tool. 3. Execute tool. 4. Call the LLM with tool response. 5. LLM gives the final response. | `500 QPM * 12 events/req = 6,000` | `6,000 * 1.5 =` **`9,000`** |
| Session writes per minute (`aiplatform.googleapis.com/session_write_requests`) | 建立或更新工作階段資源的速率。這通常小於或等於查詢速率。 | Typically \<= Peak QPM (`500`) | Typically \<= query quota (`750`) |

## 申請調整配額

如要調整大多數配額，請使用 Google Cloud 主控台。
如需詳細資訊，請參閱
[申請調整配額](https://docs.cloud.google.com/docs/quotas/help/request_increase)。

## Agent Platform 快速模式配額

Agent Platform Free Tier 快速模式使用者可免費享有下列 Agent Platform 服務配額。如需 Free Tier 與快速模式的詳細資訊，請參閱 [Agent Platform 快速模式總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt)。

> [!NOTE]
> **注意：** Agent Platform Free Tier 快速模式也有有限的模型呼叫配額。如需詳細資訊，請參閱[快速模式中可用的模型與速率限制](https://cloud.google.com/vertex-ai/generative-ai/docs/start/express-mode/overview#models)。

下列配額適用於在 Agent Platform 上部署的代理程式，針對
每個區域中的指定快速模式專案：

| 說明 | 配額 | 指標 |
|---|---|---|
| Agent Platform 資源數量上限 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_entities` |
| 每分鐘建立、刪除或更新 Agent Platform 資源 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_write_requests` |
| 每分鐘 `Query` 或 `StreamQuery` Agent Platform | 10 | `aiplatform.googleapis.com/reasoning_engine_service_query_requests` |
| 每分鐘使用 `BidiStreamQuery` API 的並行即時雙向連線 | 1 | `aiplatform.googleapis.com/reasoning_engine_service_concurrent_query_requests` |
| 每分鐘建立、刪除或更新 Agent Platform 工作階段 | 10 | `aiplatform.googleapis.com/session_write_requests` |
| 每分鐘將事件附加至 Agent Platform 工作階段 | 30 | `aiplatform.googleapis.com/session_event_append_requests` |
| 每分鐘建立、刪除或更新 Agent Platform 記憶體資源 | 10 | `aiplatform.googleapis.com/memory_bank_write_requests` |
| 每分鐘從 Memory Bank 取得、列出或擷取 | 10 | `aiplatform.googleapis.com/memory_bank_read_requests` |
