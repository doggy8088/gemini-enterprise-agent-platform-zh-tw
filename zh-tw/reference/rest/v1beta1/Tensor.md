---
title: "Tensor"
original_title: "Tensor"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor"
lastmod: "2026-06-09T17:56:58+00:00"
---

# Tensor

張量值類型。
欄位 `dtype` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType`)`` 張量的資料類型。
`shape[]` `string (https://developers.google.com/discovery/v1/type-format format)` 張量的形狀。
`boolVal[]` `boolean` 各語言中便於建立張量 proto 的類型專屬表示法。只能設定與「dtype」對應的表示法。這些值以列優先順序保存張量的扁平化表示法。

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.BOOL`
`stringVal[]` `string` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.STRING`
`bytesVal[]` `string (https://developers.google.com/discovery/v1/type-format format)` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.STRING`

Base64 編碼的字串。
`floatVal[]` `number` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.FLOAT`
`doubleVal[]` `number` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.DOUBLE`
`intVal[]` `integer` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.INT8` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.INT16` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.INT32`
`int64Val[]` `string (https://developers.google.com/discovery/v1/type-format format)` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.INT64`
`uintVal[]` `integer (https://developers.google.com/discovery/v1/type-format format)` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.UINT8` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.UINT16` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.UINT32`
`uint64Val[]` `string` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.UINT64`
`listVal[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`)`` 張量值的清單。
`structVal` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`))`` 字串對應張量的對應表。
`tensorVal` `string (https://developers.google.com/discovery/v1/type-format format)` 序列化後的原始張量內容。

Base64 編碼的字串。

| JSON 表示法 |
|---|
| ``` { "dtype": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType`), "shape": [ string ], "boolVal": [ boolean ], "stringVal": [ string ], "bytesVal": [ string ], "floatVal": [ number ], "doubleVal": [ number ], "intVal": [ integer ], "int64Val": [ string ], "uintVal": [ integer ], "uint64Val": [ string ], "listVal": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`) } ], "structVal": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`) }, ... }, "tensorVal": string } ``` |

## DataType

張量的資料類型。

| Enums ||
|---|---|
| `DATA_TYPE_UNSPECIFIED` | 不是資料類型的合法值。用於表示資料類型欄位尚未設定。 |
| `BOOL` | 所有運算裝置都應能支援的資料類型。 |
| `STRING` |   |
| `FLOAT` |   |
| `DOUBLE` |   |
| `INT8` |   |
| `INT16` |   |
| `INT32` |   |
| `INT64` |   |
| `UINT8` |   |
| `UINT16` |   |
| `UINT32` |   |
| `UINT64` |   |
