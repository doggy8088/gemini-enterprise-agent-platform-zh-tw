---
title: "方法：projects.locations.reasoningEngines.memories.patch"
original_title: "Method: projects.locations.reasoningEngines.memories.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/patch"
lastmod: "2026-06-29T20:19:22+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.memories.patch

更新一個記憶。

### 端點

patch `https://{service-endpoint}/v1beta1/{memory.name}`   
`PATCH https://{service-endpoint}/v1beta1/{memory.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`memory.name` `string` 識別碼。表示記憶的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/memories/{memory}`

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。用於指定要更新欄位的遮罩。下列欄位不可變更：

- `scope`
- `memoryType`

這是一份以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories#Memory` 執行個體。

### 回應主體

如果成功，回應主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。