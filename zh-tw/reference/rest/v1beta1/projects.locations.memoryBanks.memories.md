---
title: "資源：Memory"
original_title: "Resource: Memory"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories"
lastmod: "2026-09-02T20:34:10+00:00"
---

## 資源：Memory

記憶。
欄位 `name` `string` 識別碼。Memory 的資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/memories/{memory}`
`displayName` `string` 選填。Memory 的顯示名稱。
`description` `string` 選填。Memory 的說明。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。建立此 Memory 的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Memory 上次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`fact` `string` 選填。從來源內容擷取的語意知識。
`scope` `map (key: string, value: string)` 必填。不可變更。Memory 的範圍。記憶會在其範圍內隔離。範圍是在建立或產生記憶時定義。scope 值不得包含萬用字元 '\*'.
`revisionLabels` `map (key: string, value: string)` 選填。僅供輸入。要套用至因這項請求而建立的 Memory Revision 的標籤。
`memoryType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MemoryType`)`` 選填。記憶的類型。如果未設定，則使用 `NATURAL_LANGUAGE_COLLECTION` 類型。如果使用 `STRUCTURED_COLLECTION` 或 `STRUCTURED_PROFILE`，則必須提供 `structuredData`。
`structuredContent` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories#Memory.StructuredContent`)`` 選填。記憶的結構化內容。
`expiration` `Union type` Memory 的到期時間。如果未設定，Memory 不會自動刪除。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `expireTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。此資源視為到期的時間戳記。只要在輸入時設定了 `expiration`，輸出時*一律*會提供此欄位，無論提供的是 `expireTime` 或 `ttl`。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`ttl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。僅供輸入。此資源的 TTL。到期時間的計算方式為：現在時間 + TTL。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
互斥欄位結束。 `revision_expiration` `Union type`（僅供輸入）因這項請求而建立的 Memory Revision 的到期時間。如果未設定，Memory Bank 將改用 `MemoryBankConfig.memory_revision_default_ttl` 或全域預設值 365 天。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `revisionExpireTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。僅供輸入。修訂版視為到期的時間戳記。如果未設定，記憶修訂版將保留至手動刪除為止。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`revisionTtl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。僅供輸入。修訂版的 TTL。到期時間的計算方式為：現在時間 + TTL。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`disableMemoryRevisions` `boolean` 選填。僅供輸入。表示是否不會為這項請求建立修訂版。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "fact": string, "scope": { string: string, ... }, "revisionLabels": { string: string, ... }, "memoryType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MemoryType`), "structuredContent": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories#Memory.StructuredContent`) }, // expiration "expireTime": string, "ttl": string // Union type // revision_expiration "revisionExpireTime": string, "revisionTtl": string, "disableMemoryRevisions": boolean // Union type } ``` |

### StructuredContent

記憶的結構化值。
欄位 `data` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 必填。記憶的結構化值。
`schemaId` `string` 必填。此結構化記憶所屬的結構描述 ID。

| JSON 表示法 |
|---|
| ``` { "data": { object }, "schemaId": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories/create` | 建立記憶。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories/delete` | 刪除記憶。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories/generate` | 產生記憶。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories/get` | 取得記憶。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories/list` | 列出記憶。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories/patch` | 更新記憶。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories/retrieve` | 擷取記憶。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories/retrieveProfiles` | 擷取設定檔。 |