---
title: "資源：ReasoningEngine"
original_title: "Resource: ReasoningEngine"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines"
lastmod: "2026-09-02T20:34:10+00:00"
---

## 資源：ReasoningEngine

ReasoningEngine 提供可自訂的執行階段，讓模型決定要採取哪些動作以及採取的順序。
欄位 `name` `string` 識別碼。 ReasoningEngine 的資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`
`displayName` `string` 必填。 ReasoningEngine 的顯示名稱。
`description` `string` 選填。 ReasoningEngine 的說明。
`spec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReasoningEngineSpec`)`` 選填。 ReasoningEngine 的設定
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 ReasoningEngine 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 ReasoningEngine 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`etag` `string` 選填。 用於執行一致的讀取-修改-寫入更新。若未設定，則會執行盲目 "overwrite" 更新。
`contextSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#ReasoningEngineContextSpec`)`` 選填。 Agent Engine 子資源管理內容方式的設定。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` ReasoningEngine 的客戶自管加密金鑰規格。若設定此項目，此 ReasoningEngine 及其所有子資源都將由這個金鑰保護。
`labels` `map (key: string, value: string)` ReasoningEngine 的標籤。
`trafficConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#TrafficConfig`)`` 選填。 Reasoning Engine 的流量分配設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "spec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReasoningEngineSpec`) }, "createTime": string, "updateTime": string, "etag": string, "contextSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#ReasoningEngineContextSpec`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "labels": { string: string, ... }, "trafficConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#TrafficConfig`) } } ``` |

## ReasoningEngineContextSpec

Agent Engine 子資源管理內容方式的設定。
欄位 `memoryBankConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#MemoryBankConfig`)`` 選填。 Memory Bank 的規格，負責管理 Agent Engine 的記憶。

| JSON 表示法 |
|---|
| ``` { "memoryBankConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#MemoryBankConfig`) } } ``` |

## MemoryBankConfig

Memory Bank 的規格。
欄位 `generationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#GenerationConfig`)`` 選填。 為 Memory Bank 產生記憶方式的設定。
`similaritySearchConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#SimilaritySearchConfig`)`` 選填。 在記憶上執行相似度搜尋方式的設定。若未設定，Memory Bank 將使用預設的嵌入模型 `text-embedding-005`。
`ttlConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#TtlConfig`)`` 選填。 為 Memory Bank 中的記憶自動設定 TTL（「time-to-live」，存留時間）的方式。若未設定，不會自動套用 TTL。您可以透過修改每個 Memory 資源的 `expireTime` 明確設定 TTL。
`disableMemoryRevisions` `boolean` 若為 true，針對 Memory Bank 的任何請求都不會建立記憶修訂版本。
`structuredMemoryConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#StructuredMemoryConfig`)`` 選填。 為特定範圍整理結構化記憶的設定。

| JSON 表示法 |
|---|
| ``` { "generationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#GenerationConfig`) }, "similaritySearchConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#SimilaritySearchConfig`) }, "ttlConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#TtlConfig`) }, "disableMemoryRevisions": boolean, "structuredMemoryConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#StructuredMemoryConfig`) } ] } ``` |

## GenerationConfig

產生記憶方式的設定。
欄位 `model` `string` 選填。 用於產生記憶的模型。 格式： `projects/{project}/locations/{location}/publishers/google/models/{model}`.
`generationTriggerConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#MemoryGenerationTriggerConfig`)`` 選填。 指定使用 `IngestEvents` 產生記憶的預設觸發設定。

| JSON 表示法 |
|---|
| ``` { "model": string, "generationTriggerConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#MemoryGenerationTriggerConfig`) } } ``` |

## MemoryGenerationTriggerConfig

代表觸發產生的設定。
欄位 `generationRule` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#GenerationTriggerRule`)`` 選填。 代表決定何時清空緩衝區的作用中規則。若未設定，則會立即強制清空串流。

| JSON 表示法 |
|---|
| ``` { "generationRule": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#GenerationTriggerRule`) } } ``` |

## GenerationTriggerRule

代表決定何時清空緩衝區的作用中規則。
欄位 `eventCount` `integer` 選填。 指定在事件數量達到此上限時觸發產生。
`time_based_condition` `Union type` 代表觸發產生的時間條件。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `idleDuration` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。 指定在最近一次事件之後，若串流在指定期間內處於非作用中狀態，即觸發產生。此期間必須以分鐘為粒度。

以秒為單位的期間，最多可有九位小數，並以 '`s`' 結尾。範例：`"3.5s"`。
`fixedInterval` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。 指定以固定間隔觸發產生。此期間必須以分鐘為粒度。

以秒為單位的期間，最多可有九位小數，並以 '`s`' 結尾。範例：`"3.5s"`。
互斥欄位到此結束。 `overlap_window` `Union type` 指定要從一個產生視窗帶入下一個產生視窗的內容量，以便記憶在 GenerateMemories 呼叫之間保持連貫。帶入的事件不計入觸發規則。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `overlapEventCount` `integer` 選填。 在下一個視窗中重新納入最後 N 個已處理的事件。
互斥欄位到此結束。

| JSON 表示法 |
|---|
| ``` { "eventCount": integer, // time_based_condition "idleDuration": string, "fixedInterval": string // Union type // overlap_window "overlapEventCount": integer // Union type } ``` |

## SimilaritySearchConfig

在記憶上執行相似度搜尋方式的設定。
欄位 `embeddingModel` `string` 必填。 用於產生嵌入以查找相似記憶的模型。 格式： `projects/{project}/locations/{location}/publishers/google/models/{model}`.

| JSON 表示法 |
|---|
| ``` { "embeddingModel": string } ``` |

## TtlConfig

自動設定 Memory Bank 中記憶的 TTL（「time-to-live」，存留時間）的方式。
欄位 `ttl` `Union type` 自動設定 Memory Bank 中記憶的 TTL 的設定。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `defaultTtl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。 Memory Bank 中記憶的預設 TTL 期間。此設定適用於所有建立或更新記憶的作業。

以秒為單位的期間，最多可有九位小數，並以 '`s`' 結尾。範例：`"3.5s"`。
`granularTtlConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#GranularTtlConfig`)`` 選填。 Memory Bank 中記憶的精細 TTL 設定。
互斥欄位到此結束。 `memory_revision_ttl` `Union type` 自動設定 Memory Bank 中記憶修訂版本的 TTL 的設定。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `memoryRevisionDefaultTtl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。 Memory Bank 中記憶修訂版本的預設 TTL 期間。此設定適用於所有建立記憶修訂版本的作業。若未設定，將使用預設 TTL 365 天。

以秒為單位的期間，最多可有九位小數，並以 '`s`' 結尾。範例：`"3.5s"`。
互斥欄位到此結束。

| JSON 表示法 |
|---|
| ``` { // ttl "defaultTtl": string, "granularTtlConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#GranularTtlConfig`) } // Union type // memory_revision_ttl "memoryRevisionDefaultTtl": string // Union type } ``` |

## GranularTtlConfig

根據建立或更新記憶的動作，為 Memory Bank 中的記憶設定 TTL 的設定。
欄位 `createTtl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。 透過 CreateMemory 上傳的記憶的 TTL 期間。

以秒為單位的期間，最多可有九位小數，並以 '`s`' 結尾。範例：`"3.5s"`。
`generateCreatedTtl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。 透過 GenerateMemories 新產生記憶的 TTL 期間（`GenerateMemoriesResponse.GeneratedMemory.Action.CREATED`）。

以秒為單位的期間，最多可有九位小數，並以 '`s`' 結尾。範例：`"3.5s"`。
`generateUpdatedTtl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。 透過 GenerateMemories 更新記憶的 TTL 期間（`GenerateMemoriesResponse.GeneratedMemory.Action.UPDATED`）。如果是 UPDATE 動作，現有記憶的 `expireTime` 將會更新為新值（現在時間 + TTL）。

以秒為單位的期間，最多可有九位小數，並以 '`s`' 結尾。範例：`"3.5s"`。

| JSON 表示法 |
|---|
| ``` { "createTtl": string, "generateCreatedTtl": string, "generateUpdatedTtl": string } ``` |

## StructuredMemoryConfig

代表為特定範圍整理結構化記憶的設定。
欄位 `scopeKeys[]` `string` 選填。 代表要使用此設定的範圍鍵（例如 'userId'）。請求的範圍必須包含所有提供的鍵，設定才會生效（順序無關）。若為空，則此設定將用於所有沒有更具體設定的請求。每個 Memory Bank 僅允許一個預設設定。
`schemaConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#SchemaConfig`)`` 選填。 代表結構化記憶結構描述的設定。

| JSON 表示法 |
|---|
| ``` { "scopeKeys": [ string ], "schemaConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#SchemaConfig`) } ] } ``` |

## SchemaConfig

結構化記憶的結構描述設定。
欄位 `id` `string` 必填。 代表結構描述的 ID。長度必須為 1-63 個字元，以小寫字母開頭，並由小寫字母、數字與連字號組成。
`schema` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Schema`)`` 必填。 代表結構化記憶的 OpenAPI 結構描述。當 `memoryType` 為 `STRUCTURED_PROFILE` 時，結構描述的 `type` 不可為 `ARRAY`。
`memoryType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MemoryType`)`` 選填。 代表與此結構描述相關聯的結構化記憶類型。若未設定，則會使用 `STRUCTURED_PROFILE`。
`jsonSchema` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。 代表結構化記憶的 JSON Schema。

| JSON 表示法 |
|---|
| ``` { "id": string, "schema": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Schema`) }, "memoryType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MemoryType`), "jsonSchema": value } ``` |

## TrafficConfig

流量分配設定。
欄位 `traffic_split` `Union type` 流量分配設定。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `trafficSplitManual` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#TrafficSplitManual`)`` 選填。 手動流量分配設定，使用者可指定 Runtime Revision ID 以及要傳送至各修訂版本的流量百分比。
`trafficSplitAlwaysLatest` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#TrafficSplitAlwaysLatest`)`` 選填。 流量分配設定，其中所有流量都會傳送至最新的 Runtime Revision。
互斥欄位到此結束。

| JSON 表示法 |
|---|
| ``` { // traffic_split "trafficSplitManual": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#TrafficSplitManual`) }, "trafficSplitAlwaysLatest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#TrafficSplitAlwaysLatest`) } // Union type } ``` |

## TrafficSplitManual

手動流量分配設定，使用者可指定 Runtime Revision ID 以及要傳送至各修訂版本的流量百分比。
欄位 `targets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#Target`)`` Runtimes Revisions 的流量目標清單。百分比總和必須等於 100。

| JSON 表示法 |
|---|
| ``` { "targets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#Target`) } ] } ``` |

## Target

流量拆分的一個目標，指定一個 Runtime Revision 以及要傳送至該修訂版本的流量百分比。
欄位 `runtimeRevisionName` `string` 必填。 若依 Runtime Revision 分配流量，要將此部分流量傳送至的 Runtime Revision 名稱。
`percent` `integer` 必填。 指定傳送至此 Runtime Revision 的流量百分比。

| JSON 表示法 |
|---|
| ``` { "runtimeRevisionName": string, "percent": integer } ``` |

## TrafficSplitAlwaysLatest

此類型沒有欄位。
流量分配設定，其中所有流量都會傳送至最新的 Runtime Revision。

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/asyncQuery` | 使用推理引擎進行非同步查詢。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/cancelAsyncQuery` | 取消 AsyncQueryReasoningEngine 作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/create` | 建立推理引擎。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/delete` | 刪除推理引擎。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/executeCode` | 以無狀態方式執行程式碼。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/get` | 取得推理引擎。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/getIamPolicy` | 取得資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/list` | 列出 Location 中的推理引擎。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/patch` | 更新推理引擎。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/query` | 使用推理引擎進行查詢。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/setIamPolicy` | 在指定資源上設定存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/streamQuery` | 使用推理引擎串流查詢。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |