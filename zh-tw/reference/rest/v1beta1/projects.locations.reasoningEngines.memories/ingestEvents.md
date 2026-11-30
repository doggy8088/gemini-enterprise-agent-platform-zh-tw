---
title: "方法：projects.locations.reasoningEngines.memories.ingestEvents"
original_title: "Method: projects.locations.reasoningEngines.memories.ingestEvents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/ingestEvents"
lastmod: "2026-09-01T18:06:28+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.memories.ingestEvents

為 Memory Bank 擷取事件。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/memories:ingestEvents`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要擷取事件的 ReasoningEngine 資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 請求主體

請求主體包含的資料結構如下：
欄位 `streamId` `string` 選填。要擷取事件的串流 ID。若未提供，將會建立新的串流。
`generationTriggerConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#MemoryGenerationTriggerConfig`)`` 選填。透過此次擷取觸發記憶產生的設定。若未設定，串流將會立即強制排清。
`scope` `map (key: string, value: string)` 必填。應從此串流產生的記憶的範圍。系統會將具有相同範圍的記憶彙整在一起。scope 值不得包含萬用字元 '\*'.
`forceFlush` `boolean` 選填。強制排清串流中所有待處理的事件，並立即觸發記憶產生，略過 `generationTriggerConfig` 中設定的任何條件。
`source` `Union type` 要擷取的事件來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `directContentsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/IngestionDirectContentsSource`)`` 直接從請求擷取事件。
互斥欄位結束。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。
