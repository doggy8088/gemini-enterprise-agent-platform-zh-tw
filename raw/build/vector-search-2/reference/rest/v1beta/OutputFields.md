# OutputFields

Defines a output fields struct for data in DataObject.

| JSON representation |
|---|
| ``` { "dataFields": [ string ], "vectorFields": [ string ], "metadataFields": [ string ] } ``` |

| Fields ||
|---|---|
| `dataFields[]` | `string` Optional. The fields from the data fields to include in the output. |
| `vectorFields[]` | `string` Optional. The fields from the vector fields to include in the output. |
| `metadataFields[]` | `string` Optional. The fields from the DataObject metadata to include in the output. |