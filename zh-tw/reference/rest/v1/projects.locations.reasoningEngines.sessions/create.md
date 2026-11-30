---
title: "方法：projects.locations.reasoningEngines.sessions.create"
original_title: "Method: projects.locations.reasoningEngines.sessions.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.sessions/create"
lastmod: "2026-06-09T17:57:11+00:00"
---

# 方法：sessions.create

**完整名稱**：projects.locations.reasoningEngines.sessions.create

建立新的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.sessions#Session`。

### 端點

post `https://{service-endpoint}/v1/{parent}/sessions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要在其中建立工作階段的位置資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 查詢參數

`sessionId` `string` 選填。 要為工作階段使用的使用者定義 ID，此 ID 將成為工作階段資源名稱的最後一個組成部分。若未提供，Agent Platform 會為此 ID 產生一個值。

此值最多可為 63 個字元，有效字元為 `[a-z0-9-]`。第一個和最後一個字元必須是字母或數字。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.sessions#Session` 的執行個體。

### 回應主體

如果成功，回應主體會包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。