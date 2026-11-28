---
title: "UAP 的 CEL 屬性"
original_title: "CEL Attributes for UAPs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap"
lastmod: "2026-11-20T00:24:58+00:00"
---

本文件說明在為 Agent Gateway 撰寫 IAM 統一存取政策（UAP）的條件運算式時，可以使用的 Common Expression Language（CEL）屬性與函式。

如要進一步了解 UAP 概念，請參閱
[IAM UAP 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt)。
如要了解如何設定 UAP，請參閱
[建立 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)。

## 可用的 CEL 屬性


在 UAP 中，您可以使用條件運算式定義條件。運算式可以包含多個子運算式。您在每個關係子條件中使用的目的地資源類型，決定了您可以使用的屬性。

例如，在下列條件中，子運算式 `destination.unregistered.path.startsWith('/v1/statements')` 的資源類型為未註冊目的地，屬性為 `destination.unregistered.path`，而 `startsWith()` 則是 CEL 函式。

```text
destination.unregistered.host == 'finance.example.com' &&
destination.unregistered.path.startsWith('/v1/statements')
```

下表所述的屬性可用於每種資源類型：

<br />

目的地資源類型 屬性 詳細資料

### Agent Registry

`destination.is_registered` 值類型 Boolean 支援的值 `true`、`false` 支援的運算 `==`、`!=` `destination.agent_registry.resource_type` 值類型 String 支援的值 `'AGENT'`、`'ENDPOINT'`、`'MCP_SERVER'`、`'SKILL'` 支援的運算 `==`、`!=`、`in` `destination.agent_registry.location` 值類型 String 支援的值 Google Cloud 位置 ID（例如 `'global'`、`'us-central1'`） 支援的運算 `==`、`!=`、`in` `destination.agent_registry.project_id` 值類型 String 支援的值 Google Cloud 專案 ID 支援的運算 `==`、`!=`、`in`

### Agent

`destination.agent_registry.agent.name` 值類型 String 支援的值 Agent 資源名稱（`projects/PROJECT_ID/locations/LOCATION/agents/AGENT_NAME`） 支援的運算 `==`、`!=`、`in`

### MCP Server

`destination.agent_registry.mcp_server.name` 值類型 String 支援的值 MCP 伺服器資源名稱（`projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_NAME`） 支援的運算 `==`、`!=`、`in` `destination.agent_registry.mcp_server.method` 值類型 String 支援的值 MCP 方法名稱（例如 `'tools'`、`'prompts'`、`'resources'`） 支援的運算 `==`、`!=`、`in` `destination.agent_registry.mcp_server.tool.name` 值類型 String 支援的值 工具名稱（例如 `'search_code'`、`'execute'`） 支援的運算 `==`、`!=`、`in` `destination.agent_registry.mcp_server.tool.annotations.read_only_hint` 值類型 Boolean 支援的值 `true`、`false` 支援的運算 `==`、`!=` `destination.agent_registry.mcp_server.tool.annotations.destructive_hint` 值類型 Boolean 支援的值 `true`、`false` 支援的運算 `==`、`!=` `destination.agent_registry.mcp_server.tool.annotations.idempotent_hint` 值類型 Boolean 支援的值 `true`、`false` 支援的運算 `==`、`!=` `destination.agent_registry.mcp_server.tool.annotations.open_world_hint` 值類型 Boolean 支援的值 `true`、`false` 支援的運算 `==`、`!=` `destination.agent_registry.mcp_server.prompt.name` 值類型 String 支援的值 提示詞名稱 支援的運算 `==`、`!=`、`in` `destination.agent_registry.mcp_server.resource.name` 值類型 String 支援的值 資源名稱 支援的運算 `==`、`!=`、`in`

### Endpoint

`destination.agent_registry.endpoint.name` 值類型 String 支援的值 端點資源名稱（`projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_NAME`） 支援的運算 `==`、`!=`、`in`

### 未註冊目的地

`destination.unregistered.host` 值類型 String 支援的值 主機名稱（例如 `'google.com'`、`'example.com'`） 支援的運算 `==`、`!=`、`in`、`.startsWith()`、`.endsWith()`、`.contains()` `destination.unregistered.path` 值類型 String 支援的值 請求路徑（例如 `'/admin'`、`'/api/v1'`） 支援的運算 `==`、`!=`、`in`、`.startsWith()`、`.endsWith()`、`.contains()` `destination.unregistered.method` 值類型 String 支援的值 HTTP 方法（例如 `'get'`、`'post'`、`'put'`、`'delete'`） 支援的運算 `==`、`!=`、`in`

> [!NOTE]
> **注意：** `startsWith()`、`endsWith()`
> 和 `contains()` 函式（或 `STARTS_WITH`、
> `ENDS_WITH` 和 `CONTAINS`）僅支援
> `destination.unregistered.host` 和
> `destination.unregistered.path` 屬性。其他屬性不
> 支援這些字串函式。

## 後續步驟

- [建立 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)
- [管理 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap.md.txt)
- [疑難排解 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap.md.txt)

總覽

### [Agent Gateway 總覽](https://docs.cloud.google.com/iap/govern/gateways/agent-gateway-overview)


了解 Agent Gateway 的總覽。

指南

### [設定內容與業務政策](https://docs.cloud.google.com/iap/govern/policies/configure-semantic-governance)


了解如何設定內容與業務政策。

指南

### [測試政策](https://docs.cloud.google.com/iap/govern/gateways/set-up-agent-gateway#config-agent-to-anywhere)


了解如何測試政策。
