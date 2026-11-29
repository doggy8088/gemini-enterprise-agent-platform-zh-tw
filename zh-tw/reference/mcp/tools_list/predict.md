---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/predict"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `predict`

針對各種機器學習模型執行線上預測。使用此工具從您在 Agent Platform 上部署的模型取得即時推論結果。

下列範例示範如何使用 `curl` 呼叫 `predict` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "predict", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`PredictionService.Predict` 的請求訊息。

### PredictRequest

| JSON 表示法 |
|---|
| ``` { "endpoint": string, "instances": [ value ], "parameters": value, "labels": { string: string, ... } } ``` |

| 欄位 ||
|---|---|
| `endpoint` | `string` 必填。請求用來提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`|
| `instances[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 必填。做為預測呼叫輸入的執行個體。DeployedModel 可能對每個請求支援的執行個體數量設有上限；超過上限時，對於 AutoML 模型，預測呼叫會發生錯誤；對於客戶建立的模型，行為則如該模型所記錄。任何單一執行個體的結構描述可透過 Endpoint 的 DeployedModels 的 `Model's` `PredictSchemata's` `instance_schema_uri` 指定。 |
| `parameters` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 控管預測的參數。參數的結構描述可透過 Endpoint 的 DeployedModels 的 `Model's ` `PredictSchemata's` `parameters_schema_uri` 指定。 |
| `labels` | `map (key: string, value: string)` 選填。僅供 Imagen 計費使用的使用者標籤。只有 Imagen 支援標籤。對於其他使用案例，系統會忽略標籤。 包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中之一：||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法代表較大的 Int64 值，因為 JSON 格式通常不支援在其數字類型中使用這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應表。 包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態類型值的重複欄位。 |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

## 輸出結構描述

`PredictionService.Predict` 的回應訊息。

### PredictResponse

| JSON 表示法 |
|---|
| ``` { "predictions": [ value ], "deployedModelId": string, "model": string, "modelVersionId": string, "modelDisplayName": string, "metadata": value } ``` |

| 欄位 ||
|---|---|
| `predictions[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 預測呼叫輸出的預測結果。任何單一預測結果的結構描述可透過 Endpoint 的 DeployedModels 的 `Model's ` `PredictSchemata's` `prediction_schema_uri` 指定。 |
| `deployedModelId` | `string` 提供此次預測服務的 Endpoint DeployedModel 的 ID。|
| `model` | `string` 僅供輸出。部署為此次預測所命中之 DeployedModel 的模型資源名稱。|
| `modelVersionId` | `string` 僅供輸出。部署為此次預測所命中之 DeployedModel 的模型版本 ID。|
| `modelDisplayName` | `string` 僅供輸出。部署為此次預測所命中之 DeployedModel 的模型 `display name`。|
| `metadata` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 僅供輸出。模型傳回的請求層級中繼資料。中繼資料類型取決於模型的實作方式。 |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中之一：||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法代表較大的 Int64 值，因為 JSON 格式通常不支援在其數字類型中使用這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應表。 包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態類型值的重複欄位。 |

### Tool Annotations

Destructive Hint: ❌ \| Idempotent Hint: ✅ \| Read Only Hint: ✅ \| Open World Hint: ✅