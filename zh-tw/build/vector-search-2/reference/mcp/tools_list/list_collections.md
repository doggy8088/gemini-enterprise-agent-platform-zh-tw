---
title: "列出集合"
original_title: "List Collections"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections"
lastmod: "2026-10-29T11:41:51+00:00"
---

## 工具：`list_collections`

列出指定專案與位置中可用的向量搜尋集合。

下列程式碼範例示範如何使用 `curl` 呼叫 `list_collections` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "list_collections", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構定義

`list_collections` 的請求。

### ListCollectionsRequest

| JSON 表示法 |
|---|
| ``` { "projectId": string, "location": string, "pageSize": integer, "pageToken": string, "filter": string, "orderBy": string } ``` |

| 欄位 ||
|---|---|
| `projectId` | `string` 必填。專案 ID 或編號。 |
| `location` | `string` 必填。要列出 Collections 的區域，例如 `us-central1`。 |
| `pageSize` | `integer` 選填。請求的分頁大小。伺服器回傳的項目數可能少於請求數量。若未指定，伺服器會選用適當的預設值。 |
| `pageToken` | `string` 選填。識別伺服器應回傳的結果分頁的 token。 |
| `filter` | `string` 選填。篩選結果。 |
| `orderBy` | `string` 選填。結果排序方式的提示。 |

## 輸出結構定義

列出 Collections 的回應訊息

### ListCollectionsResponse

| JSON 表示法 |
|---|
| ``` { "collections": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.Collection`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

| 欄位 ||
|---|---|
| `collections[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.Collection`)`` Collection 清單 |
| `nextPageToken` | `string` 識別伺服器應回傳的結果分頁的 token。 |
| `unreachable[]` | `string` 無序清單。無法連線的位置。 |

### Collection

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "vectorSchema": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VectorField`) }, ... }, "dataSchema": { object }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EncryptionSpec`) } } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 識別碼。資源名稱 |
| `displayName` | `string` 選填。使用者指定的集合顯示名稱 |
| `description` | `string` 選填。使用者指定的集合說明 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。\[僅供輸出\] 建立時間戳記，採用 RFC 3339，產生的輸出一律會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。\[僅供輸出\] 更新時間戳記，採用 RFC 3339，產生的輸出一律會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`. |
| `labels` | `map (key: string, value: string)` 選填。以鍵值配對表示的標籤。一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `vectorSchema` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VectorField`))`` 選填。向量欄位的結構定義。只有此結構定義中的向量欄位可供搜尋。欄位名稱只能包含英數字元、底線與連字號。一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `dataSchema` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。資料的 JSON Schema。欄位名稱只能包含英數字元、底線與連字號。此結構定義必須符合 [JSON Schema Draft 7](https://json-schema.org/draft-07/schema)。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EncryptionSpec`)`` 選填。不可變更。指定 Collection 的客戶自管加密金鑰規格。設定後，此 Collection 及其所有子資源都會由此金鑰保護。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 到 253402300799 之間（含兩端，對應 0001-01-01T00:00:00Z 到 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的非負小數秒。此欄位是持續時間的奈秒部分，並非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍必須為非負且朝時間正向計數。必須介於 0 到 999,999,999 之間（含兩端）。 |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### VectorSchemaEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VectorField`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VectorField`)`` |

### VectorField

| JSON 表示法 |
|---|
| ``` { // Union field `vector_type_config` can be only one of the following: "denseVector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.DenseVectorField`) }, "sparseVector": { object (`SparseVectorField`) } // End of list of possible types for union field `vector_type_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `vector_type_config`。向量類型設定。`vector_type_config` 只能是下列其中之一： ||
| `denseVector` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.DenseVectorField`)`` 密集向量欄位。 |
| `sparseVector` | ``object (`SparseVectorField`)`` 稀疏向量欄位。 |
|   ||

### DenseVectorField

| JSON 表示法 |
|---|
| ``` { "dimensions": integer, "vertexEmbeddingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VertexEmbeddingConfig`) } } ``` |

| 欄位 ||
|---|---|
| `dimensions` | `integer` 向量欄位的維度。 |
| `vertexEmbeddingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VertexEmbeddingConfig`)`` 選填。用於為向量欄位產生嵌入的設定。若未指定，必須在 DataObject 中填入嵌入欄位。 |

### VertexEmbeddingConfig

| JSON 表示法 |
|---|
| ``` { "modelId": string, "textTemplate": string, "taskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EmbeddingTaskType`) } ``` |

| 欄位 ||
|---|---|
| `modelId` | `string` 必填。必填：要使用的嵌入模型 ID。支援的模型清單請參閱 <https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models#embeddings-models>。 |
| `textTemplate` | `string` 選填。模型輸入的文字範本。範本必須包含一或多個對 DataObject 欄位的參照，例如："Movie Title: {title} --- Movie Plot: {plot}"。使用純文字路徑時必填。 |
| `taskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EmbeddingTaskType`)`` 選填。選填：嵌入的工作類型。純文字嵌入模型必填，請參閱 <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types>；多模態嵌入模型不需要，請參閱 <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#specify-task-instructions> |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態型別值的無序對應。一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中之一： ||
| `nullValue` | `null` 表示 JSON `null`。 |
| `numberValue` | `number` 表示 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法表示較大的 Int64 值，因為 JSON 格式的數字型別一般不支援。 |
| `stringValue` | `string` 表示 JSON 字串。 |
| `boolValue` | `boolean` 表示 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 表示 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 表示 JSON 陣列。 |
|   ||

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "cryptoKeyName": string } ``` |

| 欄位 ||
|---|---|
| `cryptoKeyName` | `string` 必填。用於保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於相同區域。其格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`. |

### EmbeddingTaskType

表示嵌入將用於的工作。

| 列舉 ||
|---|---|
| `EMBEDDING_TASK_TYPE_UNSPECIFIED` | 未指定的工作類型。 |
| `RETRIEVAL_QUERY` | 指定所給文字是搜尋／擷取情境中的查詢。 |
| `RETRIEVAL_DOCUMENT` | 指定所給文字是所搜尋語料庫中的文件。 |
| `SEMANTIC_SIMILARITY` | 指定所給文字將用於 STS。 |
| `CLASSIFICATION` | 指定所給文字將被分類。 |
| `CLUSTERING` | 指定嵌入將用於叢集分析。 |
| `QUESTION_ANSWERING` | 指定嵌入將用於問答。 |
| `FACT_VERIFICATION` | 指定嵌入將用於事實查核。 |
| `CODE_RETRIEVAL_QUERY` | 指定嵌入將用於程式碼擷取。 |

### NullValue

表示 JSON `null`。

`NullValue` 是哨兵值，使用只有單一值的列舉來表示 `Value` Union type的空值。

型別為 `NullValue` 的欄位若值不是 `0`，即視為無效。大多數 ProtoJSON 序列化器不論整數值為何，都會將設定了 `null_value` 的 `Value` 輸出為 JSON `null`，因此往返轉換後會回到 `0` 值。

| 列舉 ||
|---|---|
| `NULL_VALUE` | 空值。 |

### 工具註解


[工具註解](https://modelcontextprotocol.io/specification/latest/schema#toolannotations) 會傳送給 MCP 用戶端，用來說明指定工具的基本風險。大多數用戶端會將這些提示視為不受信任，但可用來判斷何時應向使用者顯示確認提示。


連同標題字串，以下布林提示的定義如下：

- `readOnlyHint`：若為 true，工具不會修改其環境。預設值：false。
- `destructiveHint`：若為 true，工具可執行破壞性動作。若為 false，工具只能執行新增性動作。預設值：true。
- `idempotentHint`：若為 true，以相同引數重複呼叫工具，不會對其環境產生額外影響。預設值：false。
- `openWorldHint`：若為 true，工具可與外部實體的「開放世界」互動。若為 false，工具只能與內部實體互動。例如，網路搜尋工具屬於開放世界，而記憶體工具則不是。

破壞性提示：❌ \| 冪等提示：✅ \| 唯讀提示：✅ \| 開放世界提示：❌