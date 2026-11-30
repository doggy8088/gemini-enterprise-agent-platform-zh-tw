---
title: "取得 Collection"
original_title: "Get Collection"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_collection"
lastmod: "2026-10-29T11:41:55+00:00"
---

## Tool: `get_collection`

擷取特定 Collection 的結構定義與詳細資訊。

下列程式碼範例示範如何使用 `curl` 呼叫 `get_collection` MCP 工具。

| Curl Request |
|---|
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "get_collection", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## Input Schema

`get_collection` 的請求。

### GetCollectionRequest

| JSON representation |
|---|
| ``` { "projectId": string, "location": string, "collectionId": string } ``` |

| Fields ||
|---|---|
| `projectId` | `string` 必填。專案 ID 或編號。 |
| `location` | `string` 必填。Collection 所在的區域，例如 `us-central1`。 |
| `collectionId` | `string` 必填。Collection ID。 |

## Output Schema

描述 Collection 物件的訊息

### Collection

| JSON representation |
|---|
| ``` { "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "vectorSchema": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VectorField`) }, ... }, "dataSchema": { object }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EncryptionSpec`) } } ``` |

| Fields ||
|---|---|
| `name` | `string` 識別碼。資源的 name |
| `displayName` | `string` 選填。使用者指定的 Collection 顯示名稱 |
| `description` | `string` 選填。使用者指定的 Collection 說明 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。\[僅供輸出\] 建立時間戳記 使用 RFC 3339，產生的輸出一律會 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。\[僅供輸出\] 更新時間戳記 使用 RFC 3339，產生的輸出一律會 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `labels` | `map (key: string, value: string)` 選填。以鍵值配對表示的標籤。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `vectorSchema` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VectorField`))`` 選填。向量欄位的結構定義。只有此結構定義中的向量欄位可被搜尋。欄位名稱只能包含英數字元、底線與連字號。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `dataSchema` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。資料的 JSON Schema。欄位名稱只能包含英數字元、底線與連字號。結構定義必須符合 [JSON Schema Draft 7](https://json-schema.org/draft-07/schema)。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EncryptionSpec`)`` 選填。不可變更。指定 Collection 的客戶管理加密金鑰規格。若有設定，此 Collection 及其所有子資源都會由此金鑰保護。 |

### Timestamp

| JSON representation |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| Fields ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示自 Unix 紀元 1970-01-01T00:00:00Z 起的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，對應 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的非負秒數小數部分。此欄位是持續時間的奈秒部分，不是秒數的替代值。帶有小數的負秒數值，其 nanos 值仍必須為非負，且在時間上向前計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### LabelsEntry

| JSON representation |
|---|
| ``` { "key": string, "value": string } ``` |

| Fields ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### VectorSchemaEntry

| JSON representation |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VectorField`) } } ``` |

| Fields ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VectorField`)`` |

### VectorField

| JSON representation |
|---|
| ``` { // Union field `vector_type_config` can be only one of the following: "denseVector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.DenseVectorField`) }, "sparseVector": { object (`SparseVectorField`) } // End of list of possible types for union field `vector_type_config`. } ``` |

| Fields ||
|---|---|
| Union field `vector_type_config`。向量型別設定。`vector_type_config` 只能是下列其中之一： ||
| `denseVector` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.DenseVectorField`)`` 稠密向量欄位。 |
| `sparseVector` | ``object (`SparseVectorField`)`` 稀疏向量欄位。 |
|   ||

### DenseVectorField

| JSON representation |
|---|
| ``` { "dimensions": integer, "vertexEmbeddingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VertexEmbeddingConfig`) } } ``` |

| Fields ||
|---|---|
| `dimensions` | `integer` 向量欄位的維度。 |
| `vertexEmbeddingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.VertexEmbeddingConfig`)`` 選填。為向量欄位產生嵌入的設定。若未指定，必須在 DataObject 中填入嵌入欄位。 |

### VertexEmbeddingConfig

| JSON representation |
|---|
| ``` { "modelId": string, "textTemplate": string, "taskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EmbeddingTaskType`) } ``` |

| Fields ||
|---|---|
| `modelId` | `string` 必填。必填：要使用的嵌入模型 ID。支援的模型清單請參閱 <https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models#embeddings-models>。 |
| `textTemplate` | `string` 選填。模型輸入的文字範本。範本必須包含一或多個對 DataObject 中欄位的參照，例如："Movie Title: {title} --- Movie Plot: {plot}"。使用僅文字路徑時必填。 |
| `taskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EmbeddingTaskType`)`` 選填。選填：嵌入的工作型別。僅文字嵌入模型必填，請參閱 <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types> 多模態嵌入模型不需要，請參閱 <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#specify-task-instructions> |

### Struct

| JSON representation |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| Fields ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態型別值的無序對應。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON representation |
|---|
| ``` { "key": string, "value": value } ``` |

| Fields ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### Value

| JSON representation |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| Fields ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中之一： ||
| `nullValue` | `null` 表示 JSON `null`。 |
| `numberValue` | `number` 表示 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法表示較大的 Int64 值，因為 JSON 格式在其數字型別中通常不支援。 |
| `stringValue` | `string` 表示 JSON 字串。 |
| `boolValue` | `boolean` 表示 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 表示 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 表示 JSON 陣列。 |
|   ||

### ListValue

| JSON representation |
|---|
| ``` { "values": [ value ] } ``` |

| Fields ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### EncryptionSpec

| JSON representation |
|---|
| ``` { "cryptoKeyName": string } ``` |

| Fields ||
|---|---|
| `cryptoKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於相同區域。其格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### EmbeddingTaskType

表示嵌入將用於的工作。

| Enums ||
|---|---|
| `EMBEDDING_TASK_TYPE_UNSPECIFIED` | 未指定的工作型別。 |
| `RETRIEVAL_QUERY` | 指定所給文字是搜尋／檢索情境中的查詢。 |
| `RETRIEVAL_DOCUMENT` | 指定所給文字是被搜尋語料庫中的文件。 |
| `SEMANTIC_SIMILARITY` | 指定所給文字將用於 STS。 |
| `CLASSIFICATION` | 指定所給文字將被分類。 |
| `CLUSTERING` | 指定嵌入將用於叢集分析。 |
| `QUESTION_ANSWERING` | 指定嵌入將用於問答。 |
| `FACT_VERIFICATION` | 指定嵌入將用於事實查核。 |
| `CODE_RETRIEVAL_QUERY` | 指定嵌入將用於程式碼檢索。 |

### NullValue

表示 JSON `null`。

`NullValue` 是哨兵值，使用只有一個值的 enum 來表示 `Value` Union type的 null 值。

型別為 `NullValue` 的欄位若帶有 `0` 以外的值，會被視為無效。大多數 ProtoJSON 序列化器無論整數值為何，都會將設定了 `null_value` 的 `Value` 輸出為 JSON `null`，因此往返後會回到 `0` 值。

| Enums ||
|---|---|
| `NULL_VALUE` | Null 值。 |

### Tool Annotations


[Tool annotations](https://modelcontextprotocol.io/specification/latest/schema#toolannotations) 會傳送給 MCP 用戶端，用來描述指定工具的基本風險。大多數用戶端會將這些提示視為不可信，但可用來決定何時向使用者傳送確認提示。


除了標題字串之外，下列布林提示的定義如下：

- `readOnlyHint`：若為 true，表示工具不會修改其環境。預設值：false。
- `destructiveHint`：若為 true，表示工具可執行破壞性動作。若為 false，表示工具只能執行新增性動作。預設值：true。
- `idempotentHint`：若為 true，表示以相同引數重複呼叫工具，不會對其環境產生額外影響。預設值：false。
- `openWorldHint`：若為 true，表示工具可與外部實體的「開放世界」互動。若為 false，表示工具只能與內部實體互動。舉例來說，Web 搜尋工具屬於開放世界，而記憶體工具則不屬於開放世界。

Destructive Hint: ❌ \| Idempotent Hint: ✅ \| Read Only Hint: ✅ \| Open World Hint: ❌
