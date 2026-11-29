---
title: "Schema"
original_title: "Schema"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema"
lastmod: "2026-06-09T17:57:15+00:00"
---

# Schema

定義輸入與輸出資料的結構描述。這是 [OpenAPI 3.0 Schema Object](https://spec.openapis.org/oas/v3.0.3#schema-object) 的子集。
欄位 `type` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema#Type`)`` 選填。結構描述欄位的資料類型。
`format` `string` 選填。資料的格式。對於 `NUMBER` 類型，格式可以是 `float` 或 `double`。對於 `INTEGER` 類型，格式可以是 `int32` 或 `int64`。對於 `STRING` 類型，格式可以是 `email`、`byte`、`date`、`date-time`、`password` 以及其他格式，可進一步細化資料類型。
`title` `string` 選填。結構描述的標題。
`description` `string` 選填。描述資料。模型會使用此欄位來瞭解結構描述的用途與使用方式。最佳做法是在此處為結構描述及其屬性提供清楚且具描述性的說明，而不是寫在提示詞中。
`nullable` `boolean` 選填。表示此欄位的值是否可以為 null。
`default` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。若未指定欄位時要使用的預設值。
`items` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`)`` 選填。若類型為 `ARRAY`，`items` 會指定陣列中元素的結構描述。
`minItems` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若類型為 `ARRAY`，`minItems` 會指定陣列中項目的最小數量。
`maxItems` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若類型為 `ARRAY`，`maxItems` 會指定陣列中項目的最大數量。
`enum[]` `string` 選填。欄位的可能值。此欄位可用於將值限制為一組固定值。若要將欄位標記為列舉，請將 `format` 設為 `enum`，並在 `enum` 中提供可能值的清單。例如：1. 定義方向：`{type:STRING, format:enum, enum:["EAST", "NORTH", "SOUTH", "WEST"]}` 2. 定義公寓門牌號碼：`{type:INTEGER, format:enum, enum:["101", "201", "301"]}`
`properties` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`))`` 選填。若類型為 `OBJECT`，`properties` 是屬性名稱對應至物件各屬性結構描述定義的對應表。
`propertyOrdering[]` `string` 選填。屬性在順序重要之處顯示或使用的順序。這不是 OpenAPI 規格中的標準欄位，但可用於控制屬性的順序。
`required[]` `string` 選填。若類型為 `OBJECT`，`required` 會列出必須具備的屬性名稱。
`minProperties` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若類型為 `OBJECT`，`minProperties` 會指定可提供的屬性最小數量。
`maxProperties` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若類型為 `OBJECT`，`maxProperties` 會指定可提供的屬性最大數量。
`minimum` `number` 選填。若類型為 `INTEGER` 或 `NUMBER`，`minimum` 會指定允許的最小值。
`maximum` `number` 選填。若類型為 `INTEGER` 或 `NUMBER`，`maximum` 會指定允許的最大值。
`minLength` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若類型為 `STRING`，`minLength` 會指定字串的最小長度。
`maxLength` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若類型為 `STRING`，`maxLength` 會指定字串的最大長度。
`pattern` `string` 選填。若類型為 `STRING`，`pattern` 會指定字串必須符合的規則運算式。
`example` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。此結構描述的執行個體範例。
`anyOf[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`)`` 選填。執行個體必須對 `anyOf` 中列出的任一（一或多個）子結構描述有效。
`additionalProperties` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。若 `type` 為 `OBJECT`，指定如何處理未在 `properties` 中定義的屬性。若為布林值 `false`，則不允許任何額外屬性。若為結構描述，則符合該結構描述的額外屬性才允許使用。
`ref` `string` 選填。允許參照另一個結構描述定義，以取代此結構描述。此值必須是對 `defs` 中結構描述的有效參照。

例如，下列結構描述定義了對名為 "Pet" 的結構描述節點的參照：

type: object properties: pet: ref: #/defs/Pet defs: Pet: type: object properties: name: type: string

"pet" 屬性的值是對名為 "Pet" 的結構描述節點的參照。詳情請參閱 <https://json-schema.org/understanding-json-schema/structuring>
`defs` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`))`` 選填。`defs` 提供結構描述定義的對應表，可供結構描述其他位置的 `ref` 重複使用。僅允許在結構描述的根層級使用。

| JSON 表示法 |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema#Type`), "format": string, "title": string, "description": string, "nullable": boolean, "default": value, "items": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`) }, "minItems": string, "maxItems": string, "enum": [ string ], "properties": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`) }, ... }, "propertyOrdering": [ string ], "required": [ string ], "minProperties": string, "maxProperties": string, "minimum": number, "maximum": number, "minLength": string, "maxLength": string, "pattern": string, "example": value, "anyOf": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`) } ], "additionalProperties": value, "ref": string, "defs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`) }, ... } } ``` |

## Type

type 包含 OpenAPI 資料類型清單，定義請參閱 <https://swagger.io/docs/specification/data-models/data-types/>

| 列舉 ||
|---|---|
| `TYPE_UNSPECIFIED` | 未指定，不應使用。 |
| `STRING` | OpenAPI 字串類型 |
| `NUMBER` | OpenAPI 數字類型 |
| `INTEGER` | OpenAPI 整數類型 |
| `BOOLEAN` | OpenAPI 布林值類型 |
| `ARRAY` | OpenAPI 陣列類型 |
| `OBJECT` | OpenAPI 物件類型 |
| `NULL` | Null 類型 |
