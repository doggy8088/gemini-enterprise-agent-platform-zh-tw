---
title: "查詢資料物件"
original_title: "Query Data Objects"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/query_data_objects"
lastmod: "2026-10-29T11:42:23+00:00"
---

## 工具：`query_data_objects`

使用篩選條件查詢集合中的資料物件。

下列程式碼範例示範如何使用 `curl` 呼叫 `query_data_objects` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "query_data_objects", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構定義

`query_data_objects` 的請求。

### QueryDataObjectsRequest

| JSON 表示法 |
|---|
| ``` { "projectId": string, "location": string, "collectionId": string, "filter": { object }, "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`) }, "pageSize": integer, "pageToken": string } ``` |

| 欄位 ||
|---|---|
| `projectId` | `string` 必填。專案 ID 或編號。 |
| `location` | `string` 必填。Collection 所在的區域，例如 `us-central1`。 |
| `collectionId` | `string` 必填。要查詢的 Collection ID。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 `{"genre": {"$eq": "sci-fi"}}`，以 `google.protobuf.Struct` 表示。空篩選條件（`{}`）會比對所有資料物件。否則，篩選條件中的每個 JSON 物件都必須恰好有一個鍵：可以是對應到一個運算子的欄位名稱（`{"price": {"$lt": 100}}`），或是邏輯運算子：搭配篩選條件清單的 `$and` 或 `$or`，或搭配單一篩選條件的 `$not`。欄位運算子及其值：`$eq` 與 `$ne` 接受字串、數字或 bool；`$lt`、`$lte`、`$gt` 與 `$gte` 接受數字；`$in`、`$nin` 與 `$all` 接受字串清單；`$exists` 接受 bool。單一物件中的多個鍵（隱含 AND）與隱含相等（`{"genre": "sci-fi"}`）會被拒絕；請改用 `$and` 與 `$eq`。邏輯運算子最多可巢狀 2 層，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深層的篩選條件會以 `INVALID_ARGUMENT` 拒絕。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`)`` 選填。指定要回傳哪些欄位的遮罩。 |
| `pageSize` | `integer` 選填。標準清單分頁大小。預設值為 100。最大值為 1000；超過 1000 的值會被強制設為 1000。 |
| `pageToken` | `string` 選填。先前 `query_data_objects` 呼叫所回傳的標準清單分頁 token。 |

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

### OutputFields

| JSON 表示法 |
|---|
| ``` { "dataFields": [ string ], "vectorFields": [ string ], "metadataFields": [ string ] } ``` |

| 欄位 ||
|---|---|
| `dataFields[]` | `string` 選填。要納入輸出的資料欄位。使用 `"*"` 可納入所有資料欄位。若為空，結果會省略 `data`。 |
| `vectorFields[]` | `string` 選填。要納入輸出的向量欄位。使用 `"*"` 可納入所有向量欄位。若為空，結果會省略 `vectors`。 |
| `metadataFields[]` | `string` 選填。要納入輸出的 DataObject 中繼資料欄位：`create_time`、`update_time` 與 `etag`。使用 `"*"` 可納入所有中繼資料欄位。若為空，結果會省略這些欄位。 |

### NullValue

表示 JSON `null`。

`NullValue` 是哨兵值，使用只有單一值的列舉來表示 `Value` Union type的空值。

型別為 `NullValue` 的欄位若值不是 `0`，即視為無效。大多數 ProtoJSON 序列化器不論整數值為何，都會將設定了 `null_value` 的 `Value` 輸出為 JSON `null`，因此往返轉換後會回到 `0` 值。

| 列舉 ||
|---|---|
| `NULL_VALUE` | 空值。 |

## 輸出結構定義

`DataObjectSearchService.QueryDataObjects` 的回應訊息。

### QueryDataObjectsResponse

| JSON 表示法 |
|---|
| ``` { "dataObjects": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DataObject`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `dataObjects[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DataObject`)`` 僅供輸出。符合查詢的 dataObjects 清單。 |
| `nextPageToken` | `string` 僅供輸出。用於擷取下一頁結果的 token。將其傳入 `pageToken` 即可取得該頁。 |

### DataObject

| JSON 表示法 |
|---|
| ``` { "name": string, "dataObjectId": string, "createTime": string, "updateTime": string, "data": { object }, "vectors": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`) }, ... }, "etag": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 識別碼。dataObject 的完整資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{data_object_id}` data_object_id 長度必須為 1 到 63 個字元，且須符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt). |
| `dataObjectId` | `string` 僅供輸出。dataObject 的 ID。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。dataObject 的建立時間戳記。採用 RFC 3339，產生的輸出一律會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。dataObject 的最後更新時間戳記。採用 RFC 3339，產生的輸出一律會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`. |
| `data` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。dataObject 的資料。 |
| `vectors` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`))`` 選填。dataObject 的向量。一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `etag` | `string` 選填。dataObject 的 etag。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 到 253402300799 之間（含兩端，對應 0001-01-01T00:00:00Z 到 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的非負小數秒。此欄位是持續時間的奈秒部分，並非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍必須為非負且朝時間正向計數。必須介於 0 到 999,999,999 之間（含兩端）。 |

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

### VectorsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`)`` |

### Vector

| JSON 表示法 |
|---|
| ``` { // Union field `vector_type` can be only one of the following: "dense": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DenseVector`) }, "sparse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.SparseVector`) } // End of list of possible types for union field `vector_type`. } ``` |

| 欄位 ||
|---|---|
| Union field `vector_type`。向量的類型。`vector_type` 只能是下列其中之一： ||
| `dense` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DenseVector`)`` 密集向量。 |
| `sparse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.SparseVector`)`` 稀疏向量。 |
|   ||

### DenseVector

| JSON 表示法 |
|---|
| ``` { "values": [ number ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |

### SparseVector

| JSON 表示法 |
|---|
| ``` { "values": [ number ], "indices": [ integer ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |
| `indices[]` | `integer` 必填。與各值對應的索引。 |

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