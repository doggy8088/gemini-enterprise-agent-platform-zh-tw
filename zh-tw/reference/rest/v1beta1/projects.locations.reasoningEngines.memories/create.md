---
title: "方法：projects.locations.reasoningEngines.memories.create"
original_title: "Method: projects.locations.reasoningEngines.memories.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/create"
lastmod: "2026-06-29T20:19:22+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.memories.create

建立記憶。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/memories`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其下建立 Memory 的 ReasoningEngine 資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 查詢參數

`memoryId` `string` 選填。使用者為記憶定義的 ID，將成為記憶資源名稱的最後一個組成部分。如果未提供，Agent Platform 將為此 ID 產生一個值。

此值最多可為 63 個字元，有效字元為 `[a-z0-9-]`。第一個字元必須是字母，最後一個字元必須是字母或數字。

### 請求主體

請求主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories#Memory` 執行個體。

### 回應主體

如果成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。