---
title: "方法：projects.locations.reasoningEngines.sessions.appendEvent"
original_title: "Method: projects.locations.reasoningEngines.sessions.appendEvent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.sessions/appendEvent"
lastmod: "2026-06-09T17:57:02+00:00"
---

# 方法：sessions.appendEvent

**完整名稱**：projects.locations.reasoningEngines.sessions.appendEvent

將事件附加至指定的工作階段。

### 端點

post `https://{service-endpoint}/v1/{name}:appendEvent`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。 要附加事件的工作階段資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sessions/{session}`

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/SessionEvent` 的執行個體。

### 回應主體

如果成功，回應主體為空。