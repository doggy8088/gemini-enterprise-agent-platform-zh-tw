---
title: "方法：notebookRuntimes.stop"
original_title: "Method: notebookRuntimes.stop"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/stop"
lastmod: "2026-06-09T17:56:17+00:00"
---

# 方法：notebookRuntimes.stop

**完整名稱**：projects.locations.notebookRuntimes.stop

停止 NotebookRuntime。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:stop`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints) 之一。

### 路徑參數

`name` `string` 必填。欲停止的 NotebookRuntime 資源名稱。不檢查名稱是否符合有效的 NotebookRuntime 資源名稱格式；若 Spanner 中沒有此 NotebookRuntime，直接擲出 NotFound 例外。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。
