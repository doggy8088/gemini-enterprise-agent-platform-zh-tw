---
title: "方法：projects.locations.reasoningEngines.memories.generate"
original_title: "Method: projects.locations.reasoningEngines.memories.generate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/generate"
lastmod: "2026-09-01T18:06:28+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.memories.generate

產生記憶。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/memories:generate`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要為其產生記憶的 ReasoningEngine 的資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `disableConsolidation` `boolean` 選填。如果為 true，產生的記憶將不會與現有記憶合併；所有產生的記憶都會以新記憶的形式新增，無論是否與現有記憶重複或矛盾。根據預設，記憶合併為啟用狀態。
`scope` `map (key: string, value: string)` 選填。應產生之記憶的範圍。相同範圍的記憶將會合併。除非範圍已在來源內容中定義，否則必須提供。如果提供了 `scope`，將會覆寫來源內容中定義的範圍。scope 值不得包含萬用字元 '\*'.
`source` `Union type` 用於產生記憶的來源內容。`source` 只能是下列其中之一： `vertexSessionSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/VertexSessionSource`)`` 定義 Vertex 工作階段，做為產生記憶的來源內容。
`directContentsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectContentsSource`)`` 定義直接內容來源，做為產生記憶的來源內容。
`directMemoriesSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectMemoriesSource`)`` 定義應上傳至 Memory Bank 的直接記憶來源。這與 `memories.create` 類似，但允許在相同範圍內合併這些新記憶與現有記憶。
`revision_expiration` `Union type` 因這項請求而建立的 Memory Revision 的到期時間。如果未設定，Memory Bank 將改用 `MemoryBankConfig.memory_revision_default_ttl` 或全域預設值 365 天。`revision_expiration` 只能是下列其中之一： `revisionExpireTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。修訂版視為到期的時間戳記。如果未設定，記憶修訂版將保留至手動刪除為止。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`revisionTtl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。修訂版的 TTL。到期時間的計算方式為：現在時間 + TTL。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。

### 回應主體

如果成功，回應主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。