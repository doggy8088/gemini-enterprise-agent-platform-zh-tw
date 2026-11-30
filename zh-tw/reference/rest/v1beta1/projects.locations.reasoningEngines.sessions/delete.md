---
title: "方法：sessions.delete"
original_title: "Method: sessions.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/delete"
lastmod: "2026-06-09T17:56:54+00:00"
---

# 方法：sessions.delete

**完整名稱**：projects.locations.reasoningEngines.sessions.delete

刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session` 的詳細資訊。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。工作階段的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sessions/{session}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。