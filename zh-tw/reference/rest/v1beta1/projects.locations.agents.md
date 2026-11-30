---
title: "資源：Agent"
original_title: "Resource: Agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents"
lastmod: "2026-11-07T05:27:57+00:00"
---

## 資源：Agent

Vertex Agent 包含 LLM 執行特定任務所需的指示與設定。
欄位 `name` `string` 識別碼。此 Agent 的資源名稱。格式：`projects/{project}/locations/{location}/agents/{agent}`.
`id` `string` 不可變更。使用者為此 Agent 指定的 id。此 id 會成為 Agent 資源名稱的最後一個組成部分。若未提供，Agent Platform 會為此 id 產生一個值。此 id 最多可為 63 個字元，且必須符合規則運算式 `[a-z]([a-z0-9-]{0,61}[a-z0-9])?`.
`created` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Agent 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 之外的偏移量也接受。例如：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`.
`updated` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Agent 上次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 之外的偏移量也接受。例如：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`.
`object` `string` 僅供輸出。此資源的物件類型。對於 Agent，此值為 `agent`.
`base_agent` `string` 必填。不可變更。此 Agent 的基礎 Agent。支援的值： \* `antigravity-preview-05-2026`

不可變更：`agents.patch` 會拒絕變更，包括清除此欄位。此 Agent 的種類是在建立 Agent 時由此欄位推導而來並記錄下來；之後不會重新計算，因此稍後變更會讓 Agent 被描述為一種，卻表現為另一種。請改為建立新的 Agent。
`metadata` `map (key: string, value: string)` 選填。此 Agent 的中繼資料。
`description` `string` 選填。此 Agent 的說明。
`system_instruction` `string` 選填。此 Agent 應遵循的指示。這些指示會以系統指示的形式傳遞給 LLM。
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents#AgentTool`)`` 選填。此 Agent 可用的工具。
`environment` `Union type` 此 Agent 的環境設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `base_environment` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。此 Agent 的基礎環境設定。有效類型：

- 環境 id 的字串值，或 `remote` 為預設值。
- `environment_config` 的結構值。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "id": string, "created": string, "updated": string, "object": string, "base_agent": string, "metadata": { string: string, ... }, "description": string, "system_instruction": string, "tools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents#AgentTool`) } ], // environment "base_environment": value // Union type } ``` |

## AgentTool

工具會在執行任務的過程中，提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents#Agent` 可用的一系列動作。

MCP 伺服器工具的 JSON 範例：{ "type": "mcpServer", "name": "my-mcp-server", "url": "https://api.example.com/mcp", "headers": { "Authorization": "Bearer token123" } }
欄位 `type` `string` 必填。工具的類型。支援的類型：

- `audio_generation`
- `endpoint`
- `google_search`
- `imageGeneration`
- `mcp_server`
- `speech_generation`
- `url_context`
- `videoGeneration`
`name` `string` 選填。工具的 Google Cloud 資源名稱，用於解析工具。當 `type` 為 `mcp_server` 或 `endpoint`（在 Agent Registry 中註冊的工具）時適用，例如 `projects/{project}/locations/{location}/.../mcpServers/{id}` 或 `projects/{project}/locations/{location}/.../endpoints/{id}`.
`url` `string` 選填。執行階段參照是透過 Agent Registry 從 `name` 解析而來（`GetMcpServer` / `GetEndpoint`），因此不需要提供此欄位。
`headers` `map (key: string, value: string)` 選填。未使用；工具是透過 Agent Registry 從 `name` 解析而來。

| JSON 表示法 |
|---|
| ``` { "type": string, "name": string, "url": string, "headers": { string: string, ... } } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/create` | 建立 Agent。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/delete` | 刪除 Agent。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/get` | 擷取 Agent。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/list` | 列出呼叫者在某個位置擁有的 Agent。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/patch` | 更新 Agent。 |
