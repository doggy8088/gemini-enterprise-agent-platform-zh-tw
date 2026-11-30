---
title: "方法：projects.locations.memoryBanks.memories.delete"
original_title: "Method: projects.locations.memoryBanks.memories.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories/delete"
lastmod: "2026-07-02T09:36:03+00:00"
---

**完整名稱**：projects.locations.memoryBanks.memories.delete

刪除記憶。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 Memory 的資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/memories/{memory}`

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。