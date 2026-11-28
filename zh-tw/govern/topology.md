---
title: "拓撲"
original_title: "Topology"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology"
lastmod: "2026-11-20T00:25:24+00:00"
---

為了支援 AI 應用程式治理、設定驗證與相依性分析，您可以執行查詢，將代理程式資料與其他 Google Cloud 資料相互關聯，並以拓撲圖的形式呈現結果。

查看拓撲有兩種方式：

- 查看[代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-agent-registry-topology.md.txt)的拓撲 - 在 Agent Registry 中，您可以執行預先定義的查詢，顯示所選代理程式的進出流量。
- 查看[專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-project-topology.md.txt)的拓撲 - **Topology** 頁面提供完整的查詢功能。您可以執行預先定義的查詢，或使用視覺化查詢建構工具建立自己的查詢。

App Topology API 在 Gemini Enterprise Agent Platform 中提供這些拓撲圖功能。若要瞭解如何使用 App Topology MCP 伺服器，以及在其他產品中查看拓撲圖，請參閱
[App Topology 文件](https://docs.cloud.google.com/app-topology.md.txt)。

> [!NOTE]
> **注意：** 2026 年 10 月 15 日起，App Topology API 轉換為按用量計費的模式，其中包含每日免費資料用量配額。詳情請參閱 [App Topology 定價](https://cloud.google.com/products/app-topology/pricing)。

### 限制

資料可用性：

- 追蹤連線顯示最近一小時資料的延遲與錯誤率資訊。您無法變更時間範圍。
- 當您刪除 Developer Connect 深入分析事件時，該事件可能仍會在 App Topology 查詢結果中出現數天。
- 查詢結果僅包含符合下列條件的元件：
  - 代理程式的[功能類型](https://docs.cloud.google.com/app-hub/docs/reference/rest/v1/FunctionalType.md.txt)必須設為 `AGENT`，且使用 ADK、Gemini Enterprise 或 Cloud Run 部署；或使用 GKE 部署並向 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 註冊。
  - MCP 伺服器的[功能類型](https://docs.cloud.google.com/app-hub/docs/reference/rest/v1/FunctionalType.md.txt)必須設為 `MCP`。使用 OneMCP、GKE 或 Cloud Run 部署的第一方 MCP 伺服器會包含在內。其他 MCP 伺服器必須向 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 註冊才會包含在內。
  - 其他元件（例如工具與模型）或 Workspace Agents 不會包含在結果中。
- 當 MCP 伺服器向 Agent Registry 註冊時，App Hub 會將其分類為共用資源，在拓撲圖中不會顯示與其他節點的邊。此限制僅適用於被分類為共用資源的 MCP 伺服器，不適用於應用程式專屬資源，例如 Gemini Enterprise 資料連接器或託管於 Cloud Run 的 MCP 伺服器。
- 針對 Security Command Center 提供的安全性與法規遵循資料：
  - 所提供的資料處於[預覽版](https://cloud.google.com/products#product-launch-stages)階段
  - 資料僅適用於 Google Cloud 組織中的專案與應用程式。

## 後續步驟

- [查看專案的拓撲](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-project-topology.md.txt)。
- [查看代理程式的進出流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-agent-registry-topology.md.txt)。
