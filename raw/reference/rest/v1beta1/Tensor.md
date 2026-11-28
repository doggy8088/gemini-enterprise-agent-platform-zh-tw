# Tensor

A tensor value type.
Fields `dtype` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType`)`` The data type of tensor.
`shape[]` `string (https://developers.google.com/discovery/v1/type-format format)` Shape of the tensor.
`boolVal[]` `boolean` type specific representations that make it easy to create tensor protos in all languages. Only the representation corresponding to "dtype" can be set. The values hold the flattened representation of the tensor in row major order.

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.BOOL`
`stringVal[]` `string` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.STRING`
`bytesVal[]` `string (https://developers.google.com/discovery/v1/type-format format)` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.STRING`

A base64-encoded string.
`floatVal[]` `number` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.FLOAT`
`doubleVal[]` `number` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.DOUBLE`
`intVal[]` `integer` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.INT8` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.INT16` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.INT32`
`int64Val[]` `string (https://developers.google.com/discovery/v1/type-format format)` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.INT64`
`uintVal[]` `integer (https://developers.google.com/discovery/v1/type-format format)` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.UINT8` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.UINT16` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.UINT32`
`uint64Val[]` `string` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType.ENUM_VALUES.UINT64`
`listVal[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`)`` A list of tensor values.
`structVal` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`))`` A map of string to tensor.
`tensorVal` `string (https://developers.google.com/discovery/v1/type-format format)` Serialized raw tensor content.

A base64-encoded string.

| JSON representation |
|---|
| ``` { "dtype": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor#DataType`), "shape": [ string ], "boolVal": [ boolean ], "stringVal": [ string ], "bytesVal": [ string ], "floatVal": [ number ], "doubleVal": [ number ], "intVal": [ integer ], "int64Val": [ string ], "uintVal": [ integer ], "uint64Val": [ string ], "listVal": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`) } ], "structVal": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`) }, ... }, "tensorVal": string } ``` |

## DataType

data type of the tensor.

| Enums ||
|---|---|
| `DATA_TYPE_UNSPECIFIED` | Not a legal value for datatype. Used to indicate a datatype field has not been set. |
| `BOOL` | data types that all computation devices are expected to be capable to support. |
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