---
title: "方法：projects.locations.reasoningEngines.memories.retrieve"
original_title: "Method: projects.locations.reasoningEngines.memories.retrieve"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/retrieve"
lastmod: "2026-09-01T18:06:28+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.memories.retrieve

擷取記憶。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/memories:retrieve`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要從中擷取記憶的 ReasoningEngine 資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 請求主體

請求主體包含具有以下結構的資料：
欄位 `scope` `map (key: string, value: string)` 必填。要擷取的記憶的範圍。記憶必須具有與此處提供的範圍完全相同的範圍（`Memory.scope`），才能被擷取（鍵與值皆相同）。順序無關緊要，但區分大小寫。
`filter` `string` 選填。將套用至已擷取記憶的標準清單篩選條件。更多詳細資訊，請參閱 [AIP-160](https://google.aip.dev/160)。

支援的欄位：\* `fact` \* `createTime` \* `updateTime` \* `topics`（例如 `topics.custom_memory_topic_label: "example topic" OR
topics.managed_memory_topic: USER_PREFERENCES`）
`memoryTypes[]` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MemoryType`)`` 選填。指定要擷取的記憶類型。若此欄位為空或未提供，請求預設僅擷取 `NATURAL_LANGUAGE_COLLECTION` 類型的記憶。若已填入，請求會擷取符合任一指定 `MemoryType` 值的記憶。
`retrieval_params` `Union type` 擷取參數。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`similaritySearchParams` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SimilaritySearchParams`)`` 根據語意相似度搜尋進行擷取的參數。
`simpleRetrievalParams` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SimpleRetrievalParams`)`` 簡單（非相似度搜尋）擷取的參數。
互斥欄位結束。

### 回應主體

如果成功，回應主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveMemoriesResponse` 執行個體。