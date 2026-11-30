---
title: "DeprecatedAgentConfig"
original_title: "DeprecatedAgentConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeprecatedAgentConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

> [!WARNING]
> This item is deprecated!

已淘汰：請改用 `agentEvalData` 中的 `google.cloud.aiplatform.master.AgentConfig`。代理程式的設定。
欄位 `agentId` `string` 選填。代理程式的唯一識別碼。此 ID 用於參照此代理程式，例如用於 AgentEvent.author，或用於 `subAgents` 欄位。此 ID 在 `agents` 對應中必須是唯一的。
`agentType` `string` 選填。代理程式的類型或類別（例如 "LlmAgent"、"RouterAgent"、"ToolUseAgent"）。有助於自動評分器瞭解代理程式的預期行為。
`description` `string` 選填。代理程式角色與職責的高階說明。對於評估代理程式是否正確轉送任務至關重要。
`subAgents[]` `string` 選填。此代理程式可委派的合法代理程式 ID（名稱）清單。此清單定義了代理程式系統圖拓撲中的有向邊。
`developerInstruction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`)`` 選填。包含開發人員提供給代理程式的指示。可以是靜態內容，也可以是搭配 `AgentEvent.state_delta` 欄位使用的動態提示詞範本。
`tools_data` `Union type` 代理程式可用工具的資料。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `toolsText` `string` 包含代理程式可用工具清單的 JSON 字串，其中包含名稱、說明、參數及必要參數等資訊。
`tools` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeprecatedAgentConfig#Tools`)`` 工具清單。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "agentId": string, "agentType": string, "description": string, "subAgents": [ string ], "developerInstruction": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`) }, // tools_data "toolsText": string, "tools": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeprecatedAgentConfig#Tools`) } // Union type } ``` |

## Tools

代表代理程式的工具清單。
欄位 `tool[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`)`` 選填。工具清單：每個工具可以有多個函式宣告。

| JSON 表示法 |
|---|
| ``` { "tool": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`) } ] } ``` |
