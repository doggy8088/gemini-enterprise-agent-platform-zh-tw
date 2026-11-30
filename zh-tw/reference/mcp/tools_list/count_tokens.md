---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/count_tokens"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `count_tokens`

計算指定輸入中的 token 數量，且不會產生回應，可協助您管理速率限制，並在傳送請求之前預估請求的費用。

下列範例示範如何使用 `curl` 呼叫 `count_tokens` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "count_tokens", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`PredictionService.CountTokens` 的請求訊息。

### CountTokensRequest

| JSON 表示法 |
|---|
| ``` { "endpoint": string, "model": string, "instances": [ value ], "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`) } ], "tools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Tool`) } ], // Union field `_system_instruction` can be only one of the following: "systemInstruction": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`) } // End of list of possible types for union field `_system_instruction`. // Union field `_generation_config` can be only one of the following: "generationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GenerationConfig`) } // End of list of possible types for union field `_generation_config`. } ``` |

| 欄位 ||
|---|---|
| `endpoint` | `string` 必填。請求執行 token 計數的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `model` | `string` 選填。請求用來提供預測服務的發布者模型名稱。格式：`projects/{project}/locations/{location}/publishers/*/models/*` |
| `instances[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。作為 token 計數呼叫輸入的執行個體。結構描述與基礎模型的預測結構描述相同。 |
| `contents[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`)`` 選填。輸入內容。 |
| `tools[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Tool`)`` 選填。模型可用來產生下一個回應的 `Tools` 清單。`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行動作或一組動作，這些動作超出模型的知識與範圍。 |
| Union field `_system_instruction`。  `_system_instruction` 只能是下列其中之一：||
| `systemInstruction` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`)`` 選填。使用者為模型提供的系統指示。注意：各部分僅應使用文字，且每個部分的內容會放在各自的段落中。 |
| Union field `_generation_config`。  `_generation_config` 只能是下列其中之一：||
| `generationConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GenerationConfig`)`` 選填。模型將用來產生回應的生成設定。 |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。 值的種類。 `kind` 只能是下列其中之一：||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。此外也無法表示較大的 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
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
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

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

### Content

| JSON 表示法 |
|---|
| ``` { "role": string, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Part`) } ] } ``` |

| 欄位 ||
|---|---|
| `role` | `string` 選填。內容的產生者。必須是 'user' 或 'model'。如果未設定，服務預設會使用 'user'。 |
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Part`)`` 必填。組成單一訊息的 `Part` 物件清單。訊息的各部分可以有不同的 MIME 類型。`Content` 訊息至少必須有一個 `Part`。 |

### Part

| JSON 表示法 |
|---|
| ``` { "thought": boolean, "thoughtSignature": string, "mediaResolution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MediaResolution`) }, // Union field `data` can be only one of the following: "text": string, "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Blob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FileData`) }, "functionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionCall`) }, "functionResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponse`) }, "executableCode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExecutableCode`) }, "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CodeExecutionResult`) } // End of list of possible types for union field `data`. // Union field `metadata` can be only one of the following: "videoMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VideoMetadata`) } // End of list of possible types for union field `metadata`. } ``` |

| 欄位 ||
|---|---|
| `thought` | `boolean` 選填。表示 `part` 是否代表模型的思考過程或推理。 |
| `thoughtSignature` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。思考內容的不透明簽名，可在後續請求中重複使用。Base64 編碼的字串。 |
| `mediaResolution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MediaResolution`)`` 每個部分的媒體解析度。輸入媒體的媒體解析度。 |
| Union field `data`。  `data` 只能是下列其中之一：||
| `text` | `string` 選填。此部分的文字內容。當從 VSCode Gemini Code Assist 擴充功能傳送時，對 @提及項目的參照會轉換為 Markdown 粗體文字。例如 `@my-repo` 會由 IDE 代理程式轉換為 `**my-repo**` 並傳送。 |
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Blob`)`` 選填。此部分的內嵌資料內容。可用來在請求中加入圖片、音訊或影片。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FileData`)`` 選填。此部分的 URI 式資料。可用來加入來自 Google Cloud Storage 的檔案。 |
| `functionCall` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionCall`)`` 選填。模型傳回的預測函式呼叫。其中包含要呼叫的函式名稱，以及要傳遞給該函式的引數。 |
| `functionResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponse`)`` 選填。函式呼叫的結果。用於向模型提供其預測之函式呼叫的結果。 |
| `executableCode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExecutableCode`)`` 選填。模型產生的程式碼，預計會被執行。 |
| `codeExecutionResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CodeExecutionResult`)`` 選填。執行 `ExecutableCode` 的結果。 |
| Union field `metadata`。  `metadata` 只能是下列其中之一：||
| `videoMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VideoMetadata`)`` 選填。影片中繼資料。只有在影片資料以 inline_data 或 file_data 形式呈現時，才應指定中繼資料。 |

### Blob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。資料的原始位元組。Base64 編碼的字串。 |
| `displayName` | `string` 選填。Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅會在 `PromptMessage` 中傳回，供提示詞管理使用。只有在伺服器端工具（`code_execution`、`google_search` 和 `url_context`）啟用時，才會用於 Gemini 呼叫。 |

### FileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string` 必填。Google Cloud Storage 中檔案的 URI。 |
| `displayName` | `string` 選填。檔案的顯示名稱。用於提供標籤或檔名，以區分不同的檔案。此欄位僅會在 `PromptMessage` 中傳回，供提示詞管理使用。只有在伺服器端工具（`code_execution`、`google_search` 和 `url_context`）啟用時，才會用於 Gemini 呼叫。 |

### FunctionCall

| JSON 表示法 |
|---|
| ``` { "id": string, "name": string, "args": { object }, "partialArgs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PartialArg`) } ], "willContinue": boolean } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 選填。函式呼叫的唯一 ID。如果已填入，用戶端會執行 `function_call`，並傳回具有相符 `id` 的回應。 |
| `name` | `string` 選填。要呼叫的函式名稱。與 `FunctionDeclaration.name` 相符。 |
| `args` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 物件格式的函式參數與值。請參閱 `FunctionDeclaration.parameters`，瞭解參數詳細資料。 |
| `partialArgs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PartialArg`)`` 選填。函式呼叫的部分引數值。如果提供，代表以增量方式串流的引數／欄位。 |
| `willContinue` | `boolean` 選填。此是否為 FunctionCall 的最後一部分。如果為 true，預期接著會有另一個針對目前 FunctionCall 的部分訊息。 |

### PartialArg

| JSON 表示法 |
|---|
| ``` { "jsonPath": string, "willContinue": boolean, // Union field `delta` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean // End of list of possible types for union field `delta`. } ``` |

| 欄位 ||
|---|---|
| `jsonPath` | `string` 必填。要串流之引數的 JSON Path (RFC 9535)。<https://datatracker.ietf.org/doc/html/rfc9535>。例如："$.foo.bar\[0\].data"。 |
| `willContinue` | `boolean` 選填。此是否不是相同 json_path 的最後一部分。如果為 true，預期接著會有另一個針對目前 json_path 的 PartialArg 訊息。 |
| Union field `delta`。 串流傳輸中欄位值的差異量。 `delta` 只能是下列其中之一：||
| `nullValue` | `null` 選填。代表 Null 值。 |
| `numberValue` | `number` 選填。代表雙精度浮點數值。 |
| `stringValue` | `string` 選填。代表字串值。 |
| `boolValue` | `boolean` 選填。代表布林值。 |

### FunctionResponse

| JSON 表示法 |
|---|
| ``` { "id": string, "name": string, "response": { object }, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponsePart`) } ] } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 選填。此回應所對應之函式呼叫的 ID。由用戶端填入，以與對應的函式呼叫 `id` 相符。 |
| `name` | `string` 必填。要呼叫的函式名稱。與 `FunctionDeclaration.name` 和 `FunctionCall.name` 相符。 |
| `response` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 必填。JSON 物件格式的函式回應。使用 "output" 索引鍵指定函式輸出，使用 "error" 索引鍵指定錯誤詳細資料（如有）。如果未指定 "output" 和 "error" 索引鍵，則整個 "response" 會被視為函式輸出。 |
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponsePart`)`` 選填。構成函式回應的有序 `Parts`。各部分可以有不同的 IANA MIME 類型。 |

### FunctionResponsePart

| JSON 表示法 |
|---|
| ``` { // Union field `data` can be only one of the following: "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseBlob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseFileData`) } // End of list of possible types for union field `data`. } ``` |

| 欄位 ||
|---|---|
| Union field `data`。 函式回應部分的資料。 `data` 只能是下列其中之一：||
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseBlob`)`` 內嵌媒體位元組。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseFileData`)`` URI 式資料。 |

### FunctionResponseBlob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。原始位元組。Base64 編碼的字串。 |
| `displayName` | `string` 選填。Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅會在 PromptMessage 中傳回，供提示詞管理使用。目前只有在伺服器端工具 (code_execution、google_search 和 url_context) 啟用時，才會用於 Gemini GenerateContent 呼叫。 |

### FunctionResponseFileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string` 必填。URI。 |
| `displayName` | `string` 選填。檔案資料的顯示名稱。用於提供標籤或檔名，以區分不同的檔案資料。此欄位僅會在 PromptMessage 中傳回，供提示詞管理使用。目前只有在伺服器端工具 (code_execution、google_search 和 url_context) 啟用時，才會用於 Gemini GenerateContent 呼叫。 |

### ExecutableCode

| JSON 表示法 |
|---|
| ``` { "language": enum (`Language`), "code": string } ``` |

| 欄位 ||
|---|---|
| `language` | ``enum (`Language`)`` 必填。`code` 的程式設計語言。 |
| `code` | `string` 必填。要執行的程式碼。 |

### CodeExecutionResult

| JSON 表示法 |
|---|
| ``` { "outcome": enum (`Outcome`), "output": string } ``` |

| 欄位 ||
|---|---|
| `outcome` | ``enum (`Outcome`)`` 必填。程式碼執行的結果。 |
| `output` | `string` 選填。程式碼執行成功時包含 stdout，否則包含 stderr 或其他說明。 |

### VideoMetadata

| JSON 表示法 |
|---|
| ``` { "startOffset": string, "endOffset": string, "fps": number } ``` |

| 欄位 ||
|---|---|
| `startOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的開始偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `endOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的結束偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `fps` | `number` 選填。傳送給模型的影片影格率。如果未指定，預設值為 1.0。有效範圍為 (0.0, 24.0\]。 |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### MediaResolution

| JSON 表示法 |
|---|
| ``` { // Union field `value` can be only one of the following: "level": enum (`Level`) // End of list of possible types for union field `value`. } ``` |

| 欄位 ||
|---|---|
| Union field `value`。  `value` 只能是下列其中之一：||
| `level` | ``enum (`Level`)`` 用於指定媒體的 token 化品質。 |

### Tool

| JSON 表示法 |
|---|
| ``` { "functionDeclarations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.FunctionDeclaration`) } ], "retrieval": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Retrieval`) }, "googleSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleSearch`) }, "googleSearchRetrieval": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleSearchRetrieval`) }, "googleMaps": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleMaps`) }, "enterpriseWebSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.EnterpriseWebSearch`) }, "codeExecution": { object (`CodeExecution`) }, "urlContext": { object (`UrlContext`) }, "computerUse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.ComputerUse`) } } ``` |

| 欄位 ||
|---|---|
| `functionDeclarations[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.FunctionDeclaration`)`` 選填。函式工具類型。要隨目前使用者查詢一併傳遞給模型的一或多個函式宣告。模型可能會在回應中填入 `FunctionCall`，藉此決定呼叫其中一部分函式。使用者應在下一個回合中，為每個函式呼叫提供 `FunctionResponse`。模型會根據函式回應，產生最終回應給使用者。最多可提供 512 個函式宣告。 |
| `retrieval` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Retrieval`)`` 選填。擷取工具類型。系統一律會執行提供的擷取工具，以取得外部知識來回答提示詞。擷取結果會提供給模型進行生成。 |
| `googleSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleSearch`)`` 選填。GoogleSearch 工具類型。用於在模型中支援 Google Search 的工具。由 Google 提供支援。 |
| `googleSearchRetrieval (deprecated)` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleSearchRetrieval`)`` > [!WARNING] > 選填。`google_search_retrieval` 欄位已淘汰。請改用 `google_search`。此欄位適用於 Gemini 1.5 模型；`google_search` 適用於 Gemini 2.0 和更新的模型。選填。由 Google Search 提供支援的專門擷取工具。 |
| `googleMaps` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleMaps`)`` 選填。GoogleMaps 工具類型。用於在模型中支援 Google Maps 的工具。 |
| `enterpriseWebSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.EnterpriseWebSearch`)`` 選填。EnterpriseWebSearch 工具類型。用於支援搜尋公開網路資料的工具，由 Agent Platform Search 提供支援，並符合 Sec4 規範。 |
| `codeExecution` | ``object (`CodeExecution`)`` 選填。CodeExecution 工具類型。可讓模型在生成期間執行程式碼。 |
| `urlContext` | ``object (`UrlContext`)`` 選填。UrlContext 工具類型。用於支援 URL 上下文擷取的工具。 |
| `computerUse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.ComputerUse`)`` 選填。ComputerUse 工具類型。用於支援模型直接與電腦互動的工具。如果啟用，系統會自動填入電腦使用專用的函式宣告。 |

### FunctionDeclaration

| JSON 表示法 |
|---|
| ``` { "name": string, "description": string, "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, "parametersJsonSchema": value, "response": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, "responseJsonSchema": value } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。要呼叫的函式名稱。必須以字母或底線開頭。必須為 a-z、A-Z、0-9，或包含底線、句點、冒號和連字號，長度上限為 128。 |
| `description` | `string` 選填。函式的說明與用途。模型會據此決定如何呼叫函式，以及是否呼叫函式。 |
| `parameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。以 JSON Schema 物件格式說明此函式的參數。反映 Open API 3.03 參數物件。字串索引鍵：參數名稱。參數名稱區分大小寫。結構描述值：定義參數所用類型的結構描述。如果函式沒有參數，可以不設定此欄位。參數名稱必須以字母或底線開頭，且只能包含 a-z、A-Z、0-9 或底線，長度上限為 64。包含 1 個必填參數和 1 個選填參數的範例：type: OBJECT properties: param1: type: STRING param2: type: INTEGER required: - param1 |
| `parametersJsonSchema` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。以 JSON Schema 格式說明函式的參數。結構描述必須描述一個物件，其屬性即為函式的參數。例如：{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] } 此欄位與 `parameters` 互斥。 |
| `response` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。以 JSON Schema 格式說明此函式的輸出。反映 Open API 3.03 回應物件。結構描述定義了函式回應值所用的類型。 |
| `responseJsonSchema` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。以 JSON Schema 格式說明此函式的輸出。由結構描述指定的值即為函式的回應值。此欄位與 `response` 互斥。 |

### Schema

| JSON 表示法 |
|---|
| ``` { "type": enum (`Type`), "format": string, "title": string, "description": string, "nullable": boolean, "default": value, "items": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, "minItems": string, "maxItems": string, "enum": [ string ], "properties": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, ... }, "propertyOrdering": [ string ], "required": [ string ], "minProperties": string, "maxProperties": string, "minimum": number, "maximum": number, "minLength": string, "maxLength": string, "pattern": string, "example": value, "anyOf": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) } ], "additionalProperties": value, "ref": string, "defs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, ... } } ``` |

| 欄位 ||
|---|---|
| `type` | ``enum (`Type`)`` 選填。結構描述欄位的資料類型。 |
| `format` | `string` 選填。資料的格式。對於 `NUMBER` 類型，格式可以是 `float` 或 `double`。對於 `INTEGER` 類型，格式可以是 `int32` 或 `int64`。對於 `STRING` 類型，格式可以是 `email`、`byte`、`date`、`date-time`、`password`，以及其他可用於進一步細化資料類型的格式。 |
| `title` | `string` 選填。結構描述的標題。 |
| `description` | `string` 選填。說明資料。模型會使用此欄位來瞭解結構描述的用途與使用方式。最佳做法是在此處為結構描述及其屬性提供清楚且具描述性的說明，而不是寫在提示詞中。 |
| `nullable` | `boolean` 選填。表示此欄位的值是否可以為 Null。 |
| `default` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。如果未指定欄位，要使用的預設值。 |
| `items` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。如果類型為 `ARRAY`，`items` 會指定陣列中元素的結構描述。 |
| `minItems` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `ARRAY`，`min_items` 會指定陣列中項目的最小數量。 |
| `maxItems` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `ARRAY`，`max_items` 會指定陣列中項目的最大數量。 |
| `enum[]` | `string` 選填。欄位的可能值。這個欄位可用來將值限制為一組固定值。如要將欄位標記為列舉，請將 `format` 設為 `enum`，並在 `enum` 中提供可能值的清單。例如：1. 定義方向：`{type:STRING, format:enum, enum:["EAST", "NORTH", "SOUTH", "WEST"]}` 2. 定義公寓號碼：`{type:INTEGER, format:enum, enum:["101", "201", "301"]}` |
| `properties` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`))`` 選填。如果類型為 `OBJECT`，`properties` 是屬性名稱對應至物件各屬性結構描述定義的對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `propertyOrdering[]` | `string` 選填。屬性顯示或使用的順序（在順序重要的情況下）。這不是 OpenAPI 規格中的標準欄位，但可用來控制屬性的順序。 |
| `required[]` | `string` 選填。如果類型為 `OBJECT`，`required` 會列出必須提供的屬性名稱。 |
| `minProperties` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `OBJECT`，`min_properties` 會指定可提供的屬性最小數量。 |
| `maxProperties` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `OBJECT`，`max_properties` 會指定可提供的屬性最大數量。 |
| `minimum` | `number` 選填。如果類型為 `INTEGER` 或 `NUMBER`，`minimum` 會指定允許的最小值。 |
| `maximum` | `number` 選填。如果類型為 `INTEGER` 或 `NUMBER`，`maximum` 會指定允許的最大值。 |
| `minLength` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `STRING`，`min_length` 會指定字串的最小長度。 |
| `maxLength` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `STRING`，`max_length` 會指定字串的最大長度。 |
| `pattern` | `string` 選填。如果類型為 `STRING`，`pattern` 會指定字串必須符合的規則運算式。 |
| `example` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。此結構描述的執行個體範例。 |
| `anyOf[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。執行個體必須對 `any_of` 中列出的任一（一個或多個）子結構描述有效。 |
| `additionalProperties` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。如果 `type` 為 `OBJECT`，會指定如何處理 `properties` 中未定義的屬性。如果是布林值 `false`，則不允許有其他屬性。如果是結構描述，則只要其他屬性符合該結構描述，即允許有其他屬性。 |
| `ref` | `string` 選填。允許參照另一個結構描述定義，以取代此結構描述。該值必須是對 `defs` 中結構描述的有效參照。例如，下列結構描述定義了對名為 "Pet" 的結構描述節點的參照：type: object properties: pet: ref: #/defs/Pet defs: Pet: type: object properties: name: type: string "pet" 屬性的值是對名為 "Pet" 的結構描述節點的參照。詳情請參閱 <https://json-schema.org/understanding-json-schema/structuring> |
| `defs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`))`` 選填。`defs` 提供結構描述定義的對應表，可供結構描述中其他位置的 `ref` 重複使用。僅允許在結構描述的根層級使用。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### PropertiesEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` |

### DefsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` |

### Retrieval

| JSON 表示法 |
|---|
| ``` { "disableAttribution": boolean, // Union field `source` can be only one of the following: "vertexAiSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.VertexAISearch`) }, "vertexRagStore": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.VertexRagStore`) } // End of list of possible types for union field `source`. } ``` |

| 欄位 ||
|---|---|
| `disableAttribution (deprecated)` | `boolean` > [!WARNING] > 此項目已淘汰！選填。已淘汰。此選項已不再支援。 |
| Union field `source`。 擷取的來源。 `source` 只能是下列其中之一：||
| `vertexAiSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.VertexAISearch`)`` 設為使用由 Agent Platform Search 提供支援的資料來源。 |
| `vertexRagStore` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.VertexRagStore`)`` 設為使用由 Vertex RAG store 提供支援的資料來源。使用者資料是透過 VertexRagDataService 上傳。 |

### VertexAISearch

| JSON 表示法 |
|---|
| ``` { "datastore": string, "engine": string, "maxResults": integer, "filter": string, "dataStoreSpecs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.DataStoreSpec`) } ] } ``` |

| 欄位 ||
|---|---|
| `datastore` | `string` 選填。完整限定的 Agent Platform Search 資料存放區資源 ID。格式：`projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `engine` | `string` 選填。完整限定的 Agent Platform Search 引擎資源 ID。格式：`projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` |
| `maxResults` | `integer` 選填。每個查詢要傳回的搜尋結果數量。預設值為 10。允許的最大值為 10。 |
| `filter` | `string` 選填。要傳遞給搜尋 API 的篩選字串。 |
| `dataStoreSpecs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.DataStoreSpec`)`` 定義要搜尋的特定 DataStore 的規格，以及這些資料存放區的設定。只有在引擎具有多個資料存放區時，才會考量此欄位。只有在使用引擎時，才應設定此欄位。 |

### DataStoreSpec

| JSON 表示法 |
|---|
| ``` { "dataStore": string, "filter": string } ``` |

| 欄位 ||
|---|---|
| `dataStore` | `string` DataStore 的完整資源名稱，例如格式：`projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `filter` | `string` 選填。篩選規格，用於篩選 data_store 欄位所指定資料存放區中的文件。如要進一步瞭解篩選，請參閱[篩選](https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |

### VertexRagStore

| JSON 表示法 |
|---|
| ``` { "ragCorpora": [ string ], "ragResources": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RagResource`) } ], "ragRetrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RagRetrievalConfig`) }, "storeContext": boolean, // Union field `_similarity_top_k` can be only one of the following: "similarityTopK": integer // End of list of possible types for union field `_similarity_top_k`. // Union field `_vector_distance_threshold` can be only one of the following: "vectorDistanceThreshold": number // End of list of possible types for union field `_vector_distance_threshold`. } ``` |

| 欄位 ||
|---|---|
| `ragCorpora[] (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！選填。已淘汰。請改用 rag_resources。 |
| `ragResources[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RagResource`)`` 選填。RAG 來源的表示法。可用來僅指定語料庫或 ragfile。目前僅支援一個語料庫，或來自一個語料庫的多個檔案。日後我們可能會開放支援多個語料庫。 |
| `ragRetrievalConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RagRetrievalConfig`)`` 選填。RAG 查詢的擷取設定。 |
| `storeContext` | `boolean` 選填。目前僅支援 Gemini Multimodal Live API。在 Gemini Multimodal Live API 中，如果指定了 `store_context` 布林值，Gemini 會利用它自動記住用戶端與 Gemini 之間的互動，並在需要時擷取上下文，以擴增回應生成，供使用者進行持續與未來的互動。 |
| Union field `_similarity_top_k`。  `_similarity_top_k` 只能是下列其中之一：||
| `similarityTopK (deprecated)` | `integer` > [!WARNING] > 此項目已淘汰！選填。要從所選語料庫傳回的前 K 個結果數量。 |
| Union field `_vector_distance_threshold`。  `_vector_distance_threshold` 只能是下列其中之一：||
| `vectorDistanceThreshold (deprecated)` | `number` > [!WARNING] > 此項目已淘汰！選填。僅傳回向量距離小於門檻的結果。 |

### RagResource

| JSON 表示法 |
|---|
| ``` { "ragCorpus": string, "ragFileIds": [ string ] } ``` |

| 欄位 ||
|---|---|
| `ragCorpus` | `string` 選填。RagCorpora 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `ragFileIds[]` | `string` 選填。rag_file_id。檔案應位於 rag_corpus 欄位中設定的同一個 rag_corpus 內。 |

### RagRetrievalConfig

| JSON 表示法 |
|---|
| ``` { "topK": integer, "hybridSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.HybridSearch`) }, "filter": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Filter`) }, "ranking": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Ranking`) } } ``` |

| 欄位 ||
|---|---|
| `topK` | `integer` 選填。要擷取的上下文數量。 |
| `hybridSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.HybridSearch`)`` 選填。混合搜尋的設定。 |
| `filter` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Filter`)`` 選填。篩選器的設定。 |
| `ranking` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Ranking`)`` 選填。排名與重新排名的設定。 |

### HybridSearch

| JSON 表示法 |
|---|
| ``` { // Union field `_alpha` can be only one of the following: "alpha": number // End of list of possible types for union field `_alpha`. } ``` |

| 欄位 ||
|---|---|
| Union field `_alpha`。  `_alpha` 只能是下列其中之一：||
| `alpha` | `number` 選填。Alpha 值控制密集向量與稀疏向量搜尋結果之間的權重。範圍為 \[0, 1\]，其中 0 表示僅使用稀疏向量搜尋，1 表示僅使用密集向量搜尋。預設值為 0.5，可均衡地平衡稀疏與密集向量搜尋。 |

### Filter

| JSON 表示法 |
|---|
| ``` { "metadataFilter": string, // Union field `vector_db_threshold` can be only one of the following: "vectorDistanceThreshold": number, "vectorSimilarityThreshold": number // End of list of possible types for union field `vector_db_threshold`. } ``` |

| 欄位 ||
|---|---|
| `metadataFilter` | `string` 選填。用於中繼資料篩選的字串。 |
| Union field `vector_db_threshold`。 根據向量距離或向量相似度，篩選從向量資料庫擷取的上下文。 `vector_db_threshold` 只能是下列其中之一：||
| `vectorDistanceThreshold` | `number` 選填。僅傳回向量距離小於門檻的上下文。 |
| `vectorSimilarityThreshold` | `number` 選填。僅傳回向量相似度大於門檻的上下文。 |

### Ranking

| JSON 表示法 |
|---|
| ``` { // Union field `ranking_config` can be only one of the following: "rankService": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RankService`) }, "llmRanker": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.LlmRanker`) } // End of list of possible types for union field `ranking_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `ranking_config`。 排名的設定選項。目前僅支援 Rank Service。 `ranking_config` 只能是下列其中之一：||
| `rankService` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RankService`)`` 選填。Rank Service 的設定。 |
| `llmRanker` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.LlmRanker`)`` 選填。LlmRanker 的設定。 |

### RankService

| JSON 表示法 |
|---|
| ``` { // Union field `_model_name` can be only one of the following: "modelName": string // End of list of possible types for union field `_model_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_name`。  `_model_name` 只能是下列其中之一：||
| `modelName` | `string` 選填。排名服務的模型名稱。格式：`semantic-ranker-512@latest` |

### LlmRanker

| JSON 表示法 |
|---|
| ``` { // Union field `_model_name` can be only one of the following: "modelName": string // End of list of possible types for union field `_model_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_name`。  `_model_name` 只能是下列其中之一：||
| `modelName` | `string` 選填。用於排名的模型名稱。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models). |

### GoogleSearch

| JSON 表示法 |
|---|
| ``` { "excludeDomains": [ string ], // Union field `_blocking_confidence` can be only one of the following: "blockingConfidence": enum (`PhishBlockThreshold`) // End of list of possible types for union field `_blocking_confidence`. } ``` |

| 欄位 ||
|---|---|
| `excludeDomains[]` | `string` 選填。要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。範例：\["amazon.com", "facebook.com"\]。 |
| Union field `_blocking_confidence`。  `_blocking_confidence` 只能是下列其中之一：||
| `blockingConfidence` | ``enum (`PhishBlockThreshold`)`` 選填。信心水準等於或高於所選值的網站，將從搜尋結果中封鎖。 |

### GoogleSearchRetrieval

| JSON 表示法 |
|---|
| ``` { "dynamicRetrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.DynamicRetrievalConfig`) } } ``` |

| 欄位 ||
|---|---|
| `dynamicRetrievalConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.DynamicRetrievalConfig`)`` 指定給定來源的動態擷取設定。 |

### DynamicRetrievalConfig

| JSON 表示法 |
|---|
| ``` { "mode": enum (`Mode`), // Union field `_dynamic_threshold` can be only one of the following: "dynamicThreshold": number // End of list of possible types for union field `_dynamic_threshold`. } ``` |

| 欄位 ||
|---|---|
| `mode` | ``enum (`Mode`)`` 要在動態擷取中使用的預測器模式。 |
| Union field `_dynamic_threshold`。  `_dynamic_threshold` 只能是下列其中之一：||
| `dynamicThreshold` | `number` 選填。要在動態擷取中使用的門檻。如果未設定，系統會使用預設值。 |

### GoogleMaps

| JSON 表示法 |
|---|
| ``` { "enableWidget": boolean } ``` |

| 欄位 ||
|---|---|
| `enableWidget` | `boolean` 選填。如果為 true，會在回應中加入小工具上下文 token。 |

### EnterpriseWebSearch

| JSON 表示法 |
|---|
| ``` { "excludeDomains": [ string ], // Union field `_blocking_confidence` can be only one of the following: "blockingConfidence": enum (`PhishBlockThreshold`) // End of list of possible types for union field `_blocking_confidence`. } ``` |

| 欄位 ||
|---|---|
| `excludeDomains[]` | `string` 選填。要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。 |
| Union field `_blocking_confidence`。  `_blocking_confidence` 只能是下列其中之一：||
| `blockingConfidence` | ``enum (`PhishBlockThreshold`)`` 選填。信心水準等於或高於所選值的網站，將從搜尋結果中封鎖。 |

### ComputerUse

| JSON 表示法 |
|---|
| ``` { "environment": enum (`Environment`), "excludedPredefinedFunctions": [ string ] } ``` |

| 欄位 ||
|---|---|
| `environment` | ``enum (`Environment`)`` 必填。正在操作的環境。 |
| `excludedPredefinedFunctions[]` | `string` 選填。根據預設，[預先定義的函式](https://cloud.google.com/vertex-ai/generative-ai/docs/computer-use#supported-actions) 會包含在最終的模型呼叫中。其中有些函式可以明確排除，不自動加入。這有兩個用途：1. 使用更受限／不同的動作空間。2. 改進預先定義函式的定義／指示。 |

### GenerationConfig

| JSON 表示法 |
|---|
| ``` { "stopSequences": [ string ], "responseMimeType": string, "responseModalities": [ enum (`Modality`) ], "thinkingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ThinkingConfig`) }, "modelConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ModelConfig`) }, // Union field `_temperature` can be only one of the following: "temperature": number // End of list of possible types for union field `_temperature`. // Union field `_top_p` can be only one of the following: "topP": number // End of list of possible types for union field `_top_p`. // Union field `_top_k` can be only one of the following: "topK": number // End of list of possible types for union field `_top_k`. // Union field `_candidate_count` can be only one of the following: "candidateCount": integer // End of list of possible types for union field `_candidate_count`. // Union field `_max_output_tokens` can be only one of the following: "maxOutputTokens": integer // End of list of possible types for union field `_max_output_tokens`. // Union field `_response_logprobs` can be only one of the following: "responseLogprobs": boolean // End of list of possible types for union field `_response_logprobs`. // Union field `_logprobs` can be only one of the following: "logprobs": integer // End of list of possible types for union field `_logprobs`. // Union field `_presence_penalty` can be only one of the following: "presencePenalty": number // End of list of possible types for union field `_presence_penalty`. // Union field `_frequency_penalty` can be only one of the following: "frequencyPenalty": number // End of list of possible types for union field `_frequency_penalty`. // Union field `_seed` can be only one of the following: "seed": integer // End of list of possible types for union field `_seed`. // Union field `_response_schema` can be only one of the following: "responseSchema": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) } // End of list of possible types for union field `_response_schema`. // Union field `_response_json_schema` can be only one of the following: "responseJsonSchema": value // End of list of possible types for union field `_response_json_schema`. // Union field `_routing_config` can be only one of the following: "routingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RoutingConfig`) } // End of list of possible types for union field `_routing_config`. // Union field `_audio_timestamp` can be only one of the following: "audioTimestamp": boolean // End of list of possible types for union field `_audio_timestamp`. // Union field `_media_resolution` can be only one of the following: "mediaResolution": enum (`MediaResolution`) // End of list of possible types for union field `_media_resolution`. // Union field `_speech_config` can be only one of the following: "speechConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SpeechConfig`) } // End of list of possible types for union field `_speech_config`. // Union field `_enable_affective_dialog` can be only one of the following: "enableAffectiveDialog": boolean // End of list of possible types for union field `_enable_affective_dialog`. // Union field `_image_config` can be only one of the following: "imageConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageConfig`) } // End of list of possible types for union field `_image_config`. } ``` |

| 欄位 ||
|---|---|
| `stopSequences[]` | `string` 選填。會讓模型停止產生更多 token 的字元序列清單。如果產生了停止序列，輸出會在該處結束。這有助於控制輸出的長度與結構。例如，您可以使用 \["\\n", "###"\]，在換行或特定標記處停止生成。 |
| `responseMimeType` | `string` 選填。回應的 IANA 標準 MIME 類型。模型會產生符合此 MIME 類型的輸出。支援的值包括 'text/plain'（預設）和 'application/json'。必須提示模型輸出適當的回應類型，否則行為未定義。 |
| `responseModalities[]` | ``enum (`Modality`)`` 選填。回應的模態。模型會產生包含所有指定模態的回應。例如，如果此欄位設為 `[TEXT, IMAGE]`，回應會同時包含文字和圖片。 |
| `thinkingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ThinkingConfig`)`` 選填。思考功能的設定。如果為不支援思考功能的模型設定此欄位，系統會傳回錯誤。 |
| `modelConfig (deprecated)` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ModelConfig`)`` > [!WARNING] > 選填。`model_config` 欄位已淘汰，不再支援。請改用 `routing_config`。選填。模型選擇的設定。 |
| Union field `_temperature`。  `_temperature` 只能是下列其中之一：||
| `temperature` | `number` 選填。控制輸出隨機性。較高的溫度會產生更有創意、更多樣化的回應，較低的溫度則會讓輸出更可預測、更聚焦。有效範圍為 (0.0, 2.0\]。 |
| Union field `_top_p`。  `_top_p` 只能是下列其中之一：||
| `topP` | `number` 選填。指定核心取樣的門檻。模型只會考慮累積機率至少達到 `top_p` 的最小 token 集合。這有助於產生更多樣化、較不重複的回應。例如，`top_p` 為 0.9 表示模型會考慮 token，直到可選 token 的累積機率達到 0.9。建議調整溫度或 `top_p` 其中之一，但不要同時調整兩者。 |
| Union field `_top_k`。  `_top_k` 只能是下列其中之一：||
| `topK` | `number` 選填。指定 top-k 取樣的門檻。模型只會考慮下一個 token 最可能的 k 個 token。這有助於產生更連貫、較不隨機的文字。例如，`top_k` 為 40 表示模型會從 40 個最可能的單字中選擇下一個單字。 |
| Union field `_candidate_count`。  `_candidate_count` 只能是下列其中之一：||
| `candidateCount` | `integer` 選填。要產生的候選回應數量。較高的 `candidate_count` 可以提供更多選項，但也會消耗更多資源。這有助於產生多種回應並從中選擇最佳回應。 |
| Union field `_max_output_tokens`。  `_max_output_tokens` 只能是下列其中之一：||
| `maxOutputTokens` | `integer` 選填。回應中要產生的最大 token 數量。一個 token 約為四個字元。預設值因模型而異。此參數可用來控制產生文字的長度，避免回應過長。 |
| Union field `_response_logprobs`。  `_response_logprobs` 只能是下列其中之一：||
| `responseLogprobs` | `boolean` 選填。如果設為 true，系統會傳回輸出 token 的對數機率。對數機率是 token 出現在輸出中的機率的對數。對數機率越高，表示 token 越有可能被產生。這有助於分析模型對自身輸出的信心，並協助偵錯。 |
| Union field `_logprobs`。  `_logprobs` 只能是下列其中之一：||
| `logprobs` | `integer` 選填。要為每個 token 傳回的前幾大對數機率數量。可用來查看在特定位置上，哪些其他 token 被視為可能的候選 token。較高的值會傳回更多選項，但也會增加回應的大小。 |
| Union field `_presence_penalty`。  `_presence_penalty` 只能是下列其中之一：||
| `presencePenalty` | `number` 選填。對已出現在產生文字中的 token 進行懲罰。正值會鼓勵模型產生更多樣化、較不重複的文字。有效值範圍為 \[-2.0, 2.0\]。 |
| Union field `_frequency_penalty`。  `_frequency_penalty` 只能是下列其中之一：||
| `frequencyPenalty` | `number` 選填。根據 token 在產生文字中出現的頻率進行懲罰。正值有助於減少單字與片語的重複。有效值範圍為 \[-2.0, 2.0\]。 |
| Union field `_seed`。  `_seed` 只能是下列其中之一：||
| `seed` | `integer` 選填。隨機數產生器的種子。設定種子後，可以讓模型的輸出大致具有確定性。對於指定的提示詞與參數（例如 temperature、top_p 等），模型每次都會產生相同的回應。不過，這並不保證絕對確定的行為。這與 `temperature` 等參數不同，後者控制隨機性的*程度*。`seed` 可確保模型做出的「隨機」選擇在每次執行時都相同，因此對於測試與確保可重現的結果至關重要。 |
| Union field `_response_schema`。  `_response_schema` 只能是下列其中之一：||
| `responseSchema` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。讓您可以為模型的回應指定結構描述，確保輸出符合特定結構。這有助於產生結構化資料，例如 JSON。結構描述是 [OpenAPI 3.0 結構描述物件](https://spec.openapis.org/oas/v3.0.3#schema)物件的子集。設定此欄位時，您也必須將 `response_mime_type` 設為 `application/json`。 |
| Union field `_response_json_schema`。  `_response_json_schema` 只能是下列其中之一：||
| `responseJsonSchema` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。設定此欄位時，必須省略 `response_schema`，且必須將 `response_mime_type` 設為 `application/json`。 |
| Union field `_routing_config`。  `_routing_config` 只能是下列其中之一：||
| `routingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RoutingConfig`)`` 選填。路由設定。 |
| Union field `_audio_timestamp`。  `_audio_timestamp` 只能是下列其中之一：||
| `audioTimestamp` | `boolean` 選填。如果啟用，音訊時間戳記會包含在傳送給模型的請求中。這有助於將音訊與回應中的其他模態同步。 |
| Union field `_media_resolution`。  `_media_resolution` 只能是下列其中之一：||
| `mediaResolution` | ``enum (`MediaResolution`)`` 選填。輸入媒體內容取樣的 token 解析度。用於控制回應品質與用來表示媒體的 token 數量之間的取捨。較高的解析度可讓模型感知更多細節，進而產生更細緻的回應，但也會使用更多 token。這不會影響傳送給模型的圖片尺寸。 |
| Union field `_speech_config`。  `_speech_config` 只能是下列其中之一：||
| `speechConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SpeechConfig`)`` 選填。語音生成設定。 |
| Union field `_enable_affective_dialog`。  `_enable_affective_dialog` 只能是下列其中之一：||
| `enableAffectiveDialog` | `boolean` 選填。如果啟用，模型會偵測情緒並據此調整回應。例如，如果模型偵測到使用者感到沮喪，可能會提供更有同理心的回應。 |
| Union field `_image_config`。  `_image_config` 只能是下列其中之一：||
| `imageConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageConfig`)`` 選填。圖片生成功能的設定。 |

### RoutingConfig

| JSON 表示法 |
|---|
| ``` { // Union field `routing_config` can be only one of the following: "autoMode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.AutoRoutingMode`) }, "manualMode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ManualRoutingMode`) } // End of list of possible types for union field `routing_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `routing_config`。 請求的路由模式。 `routing_config` 只能是下列其中之一：||
| `autoMode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.AutoRoutingMode`)`` 在此模式下，模型會根據請求內容自動選定。 |
| `manualMode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ManualRoutingMode`)`` 在此模式下，模型由使用者手動指定。 |

### AutoRoutingMode

| JSON 表示法 |
|---|
| ``` { // Union field `_model_routing_preference` can be only one of the following: "modelRoutingPreference": enum (`ModelRoutingPreference`) // End of list of possible types for union field `_model_routing_preference`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_routing_preference`。  `_model_routing_preference` 只能是下列其中之一：||
| `modelRoutingPreference` | ``enum (`ModelRoutingPreference`)`` 模型路由偏好設定。 |

### ManualRoutingMode

| JSON 表示法 |
|---|
| ``` { // Union field `_model_name` can be only one of the following: "modelName": string // End of list of possible types for union field `_model_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_name`。  `_model_name` 只能是下列其中之一：||
| `modelName` | `string` 要使用的模型名稱。僅接受公開的 LLM 模型。 |

### SpeechConfig

| JSON 表示法 |
|---|
| ``` { "voiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`) }, "languageCode": string, "multiSpeakerVoiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MultiSpeakerVoiceConfig`) } } ``` |

| 欄位 ||
|---|---|
| `voiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`)`` 要使用的語音設定。 |
| `languageCode` | `string` 選填。語音合成的語言代碼 (ISO 639-1)。 |
| `multiSpeakerVoiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MultiSpeakerVoiceConfig`)`` 多位說話者文字轉語音請求的設定。此欄位與 `voice_config` 互斥。 |

### VoiceConfig

| JSON 表示法 |
|---|
| ``` { // Union field `voice_config` can be only one of the following: "prebuiltVoiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PrebuiltVoiceConfig`) }, "replicatedVoiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ReplicatedVoiceConfig`) } // End of list of possible types for union field `voice_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `voice_config`。 要使用的說話者設定。 `voice_config` 只能是下列其中之一：||
| `prebuiltVoiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PrebuiltVoiceConfig`)`` 預建語音的設定。 |
| `replicatedVoiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ReplicatedVoiceConfig`)`` 選填。複製語音的設定。可讓使用者從音訊樣本複製語音。 |

### PrebuiltVoiceConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_voice_name` can be only one of the following: "voiceName": string // End of list of possible types for union field `_voice_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_voice_name`。  `_voice_name` 只能是下列其中之一：||
| `voiceName` | `string` 要使用的預建語音名稱。 |

### ReplicatedVoiceConfig

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "voiceSampleAudio": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 選填。語音樣本的 MIME 類型。目前唯一支援的值為 `audio/wav`。這表示 16 位元有符號小端序 WAV 資料，取樣率為 24kHz。如果未設定，`mime_type` 預設為 `audio/wav`。 |
| `voiceSampleAudio` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。自訂語音的樣本。Base64 編碼的字串。 |

### MultiSpeakerVoiceConfig

| JSON 表示法 |
|---|
| ``` { "speakerVoiceConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SpeakerVoiceConfig`) } ] } ``` |

| 欄位 ||
|---|---|
| `speakerVoiceConfigs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SpeakerVoiceConfig`)`` 必填。說話者語音的設定清單。必須提供恰好兩個說話者語音設定。 |

### SpeakerVoiceConfig

| JSON 表示法 |
|---|
| ``` { "speaker": string, "voiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`) } } ``` |

| 欄位 ||
|---|---|
| `speaker` | `string` 必填。說話者的名稱。應與提示詞中使用的說話者名稱相同。 |
| `voiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`)`` 必填。此說話者語音的設定。 |

### ThinkingConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_include_thoughts` can be only one of the following: "includeThoughts": boolean // End of list of possible types for union field `_include_thoughts`. // Union field `_thinking_budget` can be only one of the following: "thinkingBudget": integer // End of list of possible types for union field `_thinking_budget`. // Union field `_thinking_level` can be only one of the following: "thinkingLevel": enum (`ThinkingLevel`) // End of list of possible types for union field `_thinking_level`. } ``` |

| 欄位 ||
|---|---|
| Union field `_include_thoughts`。  `_include_thoughts` 只能是下列其中之一：||
| `includeThoughts` | `boolean` 選填。如果為 true，模型會在回應中包含其思考內容。「思考內容」是模型得出最終回應所採取的中間步驟。這些內容可以深入瞭解模型的推理過程，並協助偵錯。如果此值為 true，只有在可用時才會傳回思考內容。 |
| Union field `_thinking_budget`。  `_thinking_budget` 只能是下列其中之一：||
| `thinkingBudget` | `integer` 選填。模型思考過程的 token 預算。模型會盡力維持在此預算內。可用來控制回應品質與延遲之間的取捨。 |
| Union field `_thinking_level`。  `_thinking_level` 只能是下列其中之一：||
| `thinkingLevel` | ``enum (`ThinkingLevel`)`` 選填。模型應產生的思考 token 數量。 |

### ModelConfig

| JSON 表示法 |
|---|
| ``` { "featureSelectionPreference": enum (`FeatureSelectionPreference`) } ``` |

| 欄位 ||
|---|---|
| `featureSelectionPreference` | ``enum (`FeatureSelectionPreference`)`` 必填。功能選擇偏好設定。 |

### ImageConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_image_output_options` can be only one of the following: "imageOutputOptions": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageOutputOptions`) } // End of list of possible types for union field `_image_output_options`. // Union field `_aspect_ratio` can be only one of the following: "aspectRatio": string // End of list of possible types for union field `_aspect_ratio`. // Union field `_person_generation` can be only one of the following: "personGeneration": enum (`PersonGeneration`) // End of list of possible types for union field `_person_generation`. // Union field `_image_size` can be only one of the following: "imageSize": string // End of list of possible types for union field `_image_size`. } ``` |

| 欄位 ||
|---|---|
| Union field `_image_output_options`。  `_image_output_options` 只能是下列其中之一：||
| `imageOutputOptions` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageOutputOptions`)`` 選填。產生圖片的圖片輸出格式。 |
| Union field `_aspect_ratio`。  `_aspect_ratio` 只能是下列其中之一：||
| `aspectRatio` | `string` 選填。產生圖片的期望長寬比。支援下列長寬比："1:1" "2:3"、"3:2" "3:4"、"4:3" "4:5"、"5:4" "9:16"、"16:9" "21:9" |
| Union field `_person_generation`。  `_person_generation` 只能是下列其中之一：||
| `personGeneration` | ``enum (`PersonGeneration`)`` 選填。控制模型是否可以產生人物。 |
| Union field `_image_size`。  `_image_size` 只能是下列其中之一：||
| `imageSize` | `string` 選填。指定產生圖片的大小。支援的值為 `1K`、`2K`、`4K`。如果未指定，模型會使用預設值 `1K`。 |

### ImageOutputOptions

| JSON 表示法 |
|---|
| ``` { // Union field `_mime_type` can be only one of the following: "mimeType": string // End of list of possible types for union field `_mime_type`. // Union field `_compression_quality` can be only one of the following: "compressionQuality": integer // End of list of possible types for union field `_compression_quality`. } ``` |

| 欄位 ||
|---|---|
| Union field `_mime_type`。  `_mime_type` 只能是下列其中之一：||
| `mimeType` | `string` 選填。輸出應儲存為的圖片格式。 |
| Union field `_compression_quality`。  `_compression_quality` 只能是下列其中之一：||
| `compressionQuality` | `integer` 選填。輸出圖片的壓縮品質。 |

## 輸出結構描述

`PredictionService.CountTokens` 的回應訊息。

### CountTokensResponse

| JSON 表示法 |
|---|
| ``` { "totalTokens": integer, "totalBillableCharacters": integer, "promptTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`) } ] } ``` |

| 欄位 ||
|---|---|
| `totalTokens` | `integer` 在請求中，所有執行個體累計計算的 token 總數。 |
| `totalBillableCharacters` | `integer` 在請求中，所有執行個體累計計算的計費字元總數。 |
| `promptTokensDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`)`` 僅供輸出。請求輸入中已處理的模態清單。 |

### ModalityTokenCount

| JSON 表示法 |
|---|
| ``` { "modality": enum (`Modality`), "tokenCount": integer } ``` |

| 欄位 ||
|---|---|
| `modality` | ``enum (`Modality`)`` 此 token 計數適用的模態。 |
| `tokenCount` | `integer` 此模態的 token 計數。 |

### 工具註解

Destructive Hint: ❌ \| Idempotent Hint: ✅ \| Read Only Hint: ✅ \| Open World Hint: ❌