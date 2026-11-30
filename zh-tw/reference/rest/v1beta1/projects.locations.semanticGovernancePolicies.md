---
title: "資源：SemanticGovernancePolicy"
original_title: "Resource: SemanticGovernancePolicy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies"
lastmod: "2026-10-01T20:42:27+00:00"
---

## 資源：SemanticGovernancePolicy

代表套用至特定 Agent 的治理政策，Agent 內的特定 Tool 則為選用。
欄位 `name` `string` 識別碼。SemanticGovernancePolicy 的資源名稱。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 SemanticGovernancePolicy 建立時的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 SemanticGovernancePolicy 上次更新時的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`etag` `string` 選填。用於執行一致的讀取-修改-寫入交易。若有提供 etag，僅在 etag 與目前值相符時，請求才會成功。否則會傳回 ABORTED 錯誤。
`displayName` `string` 選填。SemanticGovernancePolicy 的使用者自訂名稱。
`description` `string` 選填。SemanticGovernancePolicy 的說明。
`naturalLanguageConstraint` `string` 必填。SemanticGovernancePolicy 的自然語言限制條件。
`agent` `string` 必填。受此政策影響的 Agent 在 Agent Registry 中的名稱。格式：`projects/{project}/locations/{location}/agents/{agent}`
`mcpTools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies#McpTool`)`` 選填。受此政策影響的 McpTools。
`agentIdentity` `string` 僅供輸出。代表 Agent 的主體，供政策決策點 (PDP) 用於治理檢查。詳情請參閱 <https://docs.cloud.google.com/agent-builder/agent-engine/agent-identity>

格式：`principal://TRUST_DOMAIN/NAMESPACE/AGENT_NAME`

範例：`principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID`
`agentResponseCustomization` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies#AgentResponseCustomization`)`` 選填。用於自訂評估此政策時向終端使用者顯示的 Agent 回應設定，例如政策拒絕請求時顯示的訊息。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "etag": string, "displayName": string, "description": string, "naturalLanguageConstraint": string, "agent": string, "mcpTools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies#McpTool`) } ], "agentIdentity": string, "agentResponseCustomization": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies#AgentResponseCustomization`) } } ``` |

## McpTool

代表套用至 Agent 所使用之 MCP 工具的治理政策。
欄位 `mcpServer` `string` 必填。受此政策影響的 McpServer 在 Agent Registry 中的資源名稱。格式：`projects/{project}/locations/{location}/mcpServers/{mcpServer}`
`tools[]` `string` 必填。受此政策影響的 Agent 所使用的工具資源名稱。目前必須恰好指定一個工具。

| JSON 表示法 |
|---|
| ``` { "mcpServer": string, "tools": [ string ] } ``` |

## AgentResponseCustomization

在評估 `SemanticGovernancePolicy` 時自訂向終端使用者顯示的 Agent 回應（例如拒絕時顯示的自訂訊息）。
欄位 `denialMessage` `string` 選填。政策檢查結果為拒絕時，向終端使用者顯示的自訂訊息。可用此訊息向使用者說明理由。最多 1000 個字元。

| JSON 表示法 |
|---|
| ``` { "denialMessage": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/create` | 建立 SemanticGovernancePolicy。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/delete` | 刪除 SemanticGovernancePolicy。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/get` | 取得 SemanticGovernancePolicy。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/list` | 列出指定位置中的 SemanticGovernancePolicy。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/patch` | 更新 SemanticGovernancePolicy。 |
