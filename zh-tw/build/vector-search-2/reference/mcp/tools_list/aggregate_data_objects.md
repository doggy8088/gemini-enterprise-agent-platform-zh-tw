---
title: "彙總資料物件"
original_title: "Aggregate Data Objects"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/aggregate_data_objects"
lastmod: "2026-10-29T11:43:14+00:00"
---

## Tool: `aggregate_data_objects`

彙總 Collection 內的資料物件（例如計數）。

下列程式碼範例示範如何使用 `curl` 呼叫 `aggregate_data_objects` MCP 工具。

| Curl Request |
|---|
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "aggregate_data_objects", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## Input Schema

`aggregate_data_objects` 的請求。

### AggregateDataObjectsRequest

| JSON representation |
|---|
| ``` { "projectId": string, "location": string, "collectionId": string, "filter": { object }, "aggregate": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/aggregate_data_objects#Input.Schema.AggregationMethod`) } ``` |

| Fields ||
|---|---|
| `projectId` | `string` 必填。專案 ID 或編號。 |
| `location` | `string` 必填。Collection 所在的區域，例如 `us-central1`。 |
| `collectionId` | `string` 必填。要彙總的 Collection ID。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 `{"genre": {"$eq": "sci-fi"}}`，以 `google.protobuf.Struct` 表示。空篩選（`{}`）符合所有資料物件。否則，篩選中的每個 JSON 物件都必須恰好有一個鍵：不是欄位名稱對應到一個運算子（`{"price": {"$lt": 100}}`），就是邏輯運算子：`$and` 或 `$or` 搭配篩選清單，或 `$not` 搭配一個篩選。欄位運算子及其值：`$eq` 與 `$ne` 接受字串、數字或 bool；`$lt`、`$lte`、`$gt` 與 `$gte` 接受數字；`$in`、`$nin` 與 `$all` 接受字串清單；`$exists` 接受 bool。同一個物件中的多個鍵（隱含 AND）與隱含相等（`{"genre": "sci-fi"}`）會被拒絕；請改用 `$and` 與 `$eq`。邏輯運算子最多可巢狀 2 層，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深的篩選會以 `INVALID_ARGUMENT` 拒絕。 |
| `aggregate` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/aggregate_data_objects#Input.Schema.AggregationMethod`)`` 必填。要套用到查詢的彙總方法。 |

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

### NullValue

表示 JSON `null`。

`NullValue` 是哨兵值，使用只有一個值的 enum 來表示 `Value` Union type的 null 值。

型別為 `NullValue` 的欄位若帶有 `0` 以外的值，會被視為無效。大多數 ProtoJSON 序列化器無論整數值為何，都會將設定了 `null_value` 的 `Value` 輸出為 JSON `null`，因此往返後會回到 `0` 值。

| Enums ||
|---|---|
| `NULL_VALUE` | Null 值。 |

### AggregationMethod

彙總方法。

| Enums ||
|---|---|
| `AGGREGATION_METHOD_UNSPECIFIED` | 不應使用。 |
| `COUNT` | 計算符合篩選的資料物件數量。 |

## Output Schema

`DataObjectSearchService.AggregateDataObjects` 的回應訊息。

### AggregateDataObjectsResponse

| JSON representation |
|---|
| ``` { "aggregateResults": [ { object } ] } ``` |

| Fields ||
|---|---|
| `aggregateResults[]` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 僅供輸出。查詢的彙總結果。 |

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
