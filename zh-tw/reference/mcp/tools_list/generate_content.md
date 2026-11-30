---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `generate_content`

根據平衡的提示詞與指定的模態專屬設定來產生內容（文字、圖片等）。用於 Gemini 模型推論。

下列範例示範如何使用 `curl` 呼叫 `generate_content` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "generate_content", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

\[PredictionService.GenerateContent\] 的請求訊息。

### GenerateContentRequest

| JSON 表示法 |
|---|
| ``` { "model": string, "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`) } ], "cachedContent": string, "tools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Tool`) } ], "toolConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.ToolConfig`) }, "labels": { string: string, ... }, "safetySettings": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.SafetySetting`) } ], "modelArmorConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.ModelArmorConfig`) }, "generationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GenerationConfig`) }, // Union field `_system_instruction` can be only one of the following: "systemInstruction": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`) } // End of list of possible types for union field `_system_instruction`. } ``` |

| 欄位 ||
|---|---|
| `model` | `string` 必填。要使用的發布者模型或微調模型端點的完整名稱。發布者模型格式： `projects/{project}/locations/{location}/publishers/*/models/*` 已微調模型端點格式： `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `contents[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`)`` 必填。與模型目前對話的內容。對於單輪查詢，這是單一執行個體。對於多輪查詢，這是包含對話歷史 + 最新請求的重複欄位。 |
| `cachedContent` | `string` 選填。用於作為提供預測之上下文的快取內容名稱。注意：僅用於明確快取，使用者可控制快取（例如要快取的內容），並享有保證的成本節省。格式： `projects/{project}/locations/{location}/cachedContents/{cachedContent}` |
| `tools[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Tool`)`` 選填。清單，內含 `Tools` 模型可能會用來產生下一個回應。一個 `Tool` 是一段程式碼，可讓系統與外部系統互動，以在模型的知識與範圍之外執行某個動作或一組動作。 |
| `toolConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.ToolConfig`)`` 選填。工具設定。此設定會共用於請求中提供的所有工具。 |
| `labels` | `map (key: string, value: string)` 選填。用於請求之使用者定義中繼資料的 labels。它僅用於計費與報告。Label 鍵與值的長度不得超過 63 個字元（Unicode 碼點），且只能包含小寫字母、數字字元、底線與破折號。允許國際字元。Label 值為選填。Label 鍵必須以字母開頭。一個包含……清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `safetySettings[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.SafetySetting`)`` 選填。用於封鎖不安全內容的個別請求設定。會強制套用於 GenerateContentResponse.candidates。 |
| `modelArmorConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.ModelArmorConfig`)`` 選填。使用 Model Armor 服務進行提示詞與回應清理的設定。若已提供，則不得提供 safety_settings。 |
| `generationConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GenerationConfig`)`` 選填。生成設定。 |
| Union field `_system_instruction`. `_system_instruction` 只能是下列其中之一： ||
| `systemInstruction` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`)`` 選填。使用者為模型提供的系統指令。注意：parts 中只能使用文字，且每個 part 的內容會位於獨立段落。 |

### Content

| JSON 表示法 |
|---|
| ``` { "role": string, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Part`) } ] } ``` |

| 欄位 ||
|---|---|
| `role` | `string` 選填。內容的產生者。必須是 'user' 或 'model'。若未設定，服務會預設為 'user'。 |
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Part`)`` 必填。清單，內含 `Part` 組成單一訊息的物件。訊息的不同部分可以具有不同的 MIME 類型。一個 `Content` 訊息必須至少有一個 `Part`. |

### Part

| JSON 表示法 |
|---|
| ``` { "thought": boolean, "thoughtSignature": string, "mediaResolution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MediaResolution`) }, // Union field `data` can be only one of the following: "text": string, "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Blob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FileData`) }, "functionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionCall`) }, "functionResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponse`) }, "executableCode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExecutableCode`) }, "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CodeExecutionResult`) } // End of list of possible types for union field `data`. // Union field `metadata` can be only one of the following: "videoMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VideoMetadata`) } // End of list of possible types for union field `metadata`. } ``` |

| 欄位 ||
|---|---|
| `thought` | `boolean` 選填。表示是否 `part` 代表模型的思考流程或推理。 |
| `thoughtSignature` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。thought 的不透明簽章，以便在後續請求中重複使用。base64 編碼字串。 |
| `mediaResolution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MediaResolution`)`` 每部分媒體解析度。輸入媒體的媒體解析度。 |
| Union field `data`. `data` 只能是下列其中之一： ||
| `text` | `string` 選填。part 的文字內容。從 VSCode Gemini Code Assist 擴充功能傳送時，對 @mentioned 項目的參照會轉換為 markdown 粗體文字。例如 `@my-repo` 將轉換為並傳送為 `**my-repo**` 由 IDE 代理程式。 |
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Blob`)`` 選填。此部分的內嵌資料內容。這可用於在請求中包含圖片、音訊或影片。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FileData`)`` 選填。此 part 的 URI 型資料。這可用於包含來自 Google Cloud Storage 的檔案。 |
| `functionCall` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionCall`)`` 選填。從模型傳回的預測函式呼叫。其中包含要呼叫的函式名稱，以及要傳遞至該函式的引數。 |
| `functionResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponse`)`` 選填。函式呼叫的結果。此結果用於向模型提供其所預測的函式呼叫結果。 |
| `executableCode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExecutableCode`)`` 選填。模型產生且預期要執行的程式碼。 |
| `codeExecutionResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CodeExecutionResult`)`` 選填。執行……的結果 `ExecutableCode`. |
| Union field `metadata`. `metadata` 只能是下列其中之一： ||
| `videoMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VideoMetadata`)`` 選填。影片中繼資料。只有在影片資料以 inline_data 或 file_data 呈現時，才應指定此中繼資料。 |

### Blob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。資料的原始位元組。base64 編碼字串。 |
| `displayName` | `string` 選填。blob 的顯示名稱。用於提供標籤或檔名，以區分 blob。此欄位僅會傳回於 `PromptMessage` 用於提示詞管理。在 Gemini 呼叫中，僅當伺服器端工具（`code_execution`, `google_search`，和 `url_context`）已啟用。 |

### FileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string` 必填。Google Cloud Storage 中檔案的 URI。 |
| `displayName` | `string` 選填。檔案的顯示名稱。用於提供標籤或檔名，以區分檔案。此欄位僅會傳回於 `PromptMessage` 用於提示詞管理。在 Gemini 呼叫中，僅當伺服器端工具（`code_execution`, `google_search`，和 `url_context`）已啟用。 |

### FunctionCall

| JSON 表示法 |
|---|
| ``` { "id": string, "name": string, "args": { object }, "partialArgs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PartialArg`) } ], "willContinue": boolean } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 選填。函式呼叫的唯一 ID。若有填入，則用戶端要執行 `function_call` 並傳回具有相符……的回應 `id`. |
| `name` | `string` 選填。要呼叫的函式名稱。符合 `FunctionDeclaration.name`. |
| `args` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。以 JSON 物件格式表示的函式參數與值。請參閱 `FunctionDeclaration.parameters` ，取得參數詳細資訊。 |
| `partialArgs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PartialArg`)`` 選填。函式呼叫的部分引數值。若提供，代表以增量方式串流的引數/欄位。 |
| `willContinue` | `boolean` 選填。這是否為 FunctionCall 的最後部分。若為 true，預期會接著出現目前 FunctionCall 的另一個部分訊息。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態型別值的無序映射。物件包含一列 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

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
| Union field `kind`。值的種類。 `kind` 只能是下列其中之一： ||
| `nullValue` | `null` 代表 JSON `null`. |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（`true` 或 `false` JSON 中的常值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### PartialArg

| JSON 表示法 |
|---|
| ``` { "jsonPath": string, "willContinue": boolean, // Union field `delta` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean // End of list of possible types for union field `delta`. } ``` |

| 欄位 ||
|---|---|
| `jsonPath` | `string` 必填。指向正在串流之引數的 JSON Path（RFC 9535）。 <https://datatracker.ietf.org/doc/html/rfc9535>. 例如 "$.foo.bar\[0\].data". |
| `willContinue` | `boolean` 選填。指出這是否不是同一 json_path 的最後一部分。若為 true，預期會接著出現另一個針對目前 json_path 的 PartialArg 訊息。 |
| Union field `delta`。正在串流的欄位值差異。 `delta` 只能是下列其中之一： ||
| `nullValue` | `null` 選填。表示 null 值。 |
| `numberValue` | `number` 選填。表示 double 值。 |
| `stringValue` | `string` 選填。表示字串值。 |
| `boolValue` | `boolean` 選填。表示布林值。 |

### FunctionResponse

| JSON 表示法 |
|---|
| ``` { "id": string, "name": string, "response": { object }, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponsePart`) } ] } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 選填。此回應所針對的函式呼叫 ID。由用戶端填入，以對應相符的函式呼叫 `id`. |
| `name` | `string` 必填。要呼叫的函式名稱。符合 `FunctionDeclaration.name` 與 `FunctionCall.name`. |
| `response` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 必填。函式回應採用 JSON 物件格式。使用「output」鍵指定函式輸出，並使用「error」鍵指定錯誤詳細資料（若有）。若未指定「output」與「error」鍵，則整個「response」會視為函式輸出。 |
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponsePart`)`` 選填。已排序 `Parts` 構成函式回應的內容。各部分可能具有不同的 IANA MIME 類型。 |

### FunctionResponsePart

| JSON 表示法 |
|---|
| ``` { // Union field `data` can be only one of the following: "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseBlob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseFileData`) } // End of list of possible types for union field `data`. } ``` |

| 欄位 ||
|---|---|
| Union field `data`。函式回應部分的資料。 `data` 只能是下列其中之一： ||
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseBlob`)`` 內嵌媒體位元組。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseFileData`)`` 以 URI 為基礎的資料。 |

### FunctionResponseBlob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。原始位元組。base64 編碼的字串。 |
| `displayName` | `string` 選填。blob 的顯示名稱。用於提供標籤或檔名，以區分 blob。此欄位僅在 PromptMessage 中針對提示詞管理傳回。目前僅在啟用伺服器端工具（code_execution、google_search 和 url_context）時，用於 Gemini GenerateContent 呼叫。 |

### FunctionResponseFileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string` 必填。URI。 |
| `displayName` | `string` 選填。檔案資料的顯示名稱。用於提供標籤或檔名，以區分不同的檔案資料。此欄位僅會在供提示詞管理使用的 PromptMessage 中傳回。目前僅在啟用伺服器端工具（code_execution、google_search 和 url_context）時，才會用於 Gemini GenerateContent 呼叫。 |

### ExecutableCode

| JSON 表示法 |
|---|
| ``` { "language": enum (`Language`), "code": string } ``` |

| 欄位 ||
|---|---|
| `language` | ``enum (`Language`)`` 必填。程式語言 `code`. |
| `code` | `string` 必填。要執行的程式碼。 |

### CodeExecutionResult

| JSON 表示法 |
|---|
| ``` { "outcome": enum (`Outcome`), "output": string } ``` |

| 欄位 ||
|---|---|
| `outcome` | ``enum (`Outcome`)`` 必填。程式碼執行結果。 |
| `output` | `string` 選填。程式碼執行成功時包含 stdout，否則包含 stderr 或其他說明。 |

### VideoMetadata

| JSON 表示法 |
|---|
| ``` { "startOffset": string, "endOffset": string, "fps": number } ``` |

| 欄位 ||
|---|---|
| `startOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的開始位移。持續時間以秒為單位，最多九位小數，結尾為 '`s`」。範例： `"3.5s"`. |
| `endOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的結束位移。持續時間以秒為單位，最多九位小數，結尾為 '`s`」。範例： `"3.5s"`. |
| `fps` | `number` 選填。傳送給模型的影片影格率。若未指定，預設值為 1.0。有效範圍為 (0.0, 24.0]。 |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 到 +315,576,000,000（含）之間。附註：這些界限的計算方式為：60 秒/分 \* 60 分/小時 \* 24 小時/日 \* 365.25 日/年 \* 10000 年 |
| `nanos` | `integer` 時間範圍中以奈秒解析度表示、帶正負號的秒數分數。小於一秒的持續時間會以 0 表示 `seconds` 欄位，以及正或負的 `nanos` 欄位。對於一秒或更長的持續時間，非零值用於 `nanos` 欄位必須與該 `seconds` 欄位。必須介於 -999,999,999 到 +999,999,999（含）之間。 |

### MediaResolution

| JSON 表示法 |
|---|
| ``` { // Union field `value` can be only one of the following: "level": enum (`Level`) // End of list of possible types for union field `value`. } ``` |

| 欄位 ||
|---|---|
| Union field `value`. `value` 只能是下列其中之一： ||
| `level` | ``enum (`Level`)`` 用於指定媒體的 tokenization 品質。 |

### Tool

| JSON 表示法 |
|---|
| ``` { "functionDeclarations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.FunctionDeclaration`) } ], "retrieval": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Retrieval`) }, "googleSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleSearch`) }, "googleSearchRetrieval": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleSearchRetrieval`) }, "googleMaps": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleMaps`) }, "enterpriseWebSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.EnterpriseWebSearch`) }, "codeExecution": { object (`CodeExecution`) }, "urlContext": { object (`UrlContext`) }, "computerUse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.ComputerUse`) } } ``` |

| 欄位 ||
|---|---|
| `functionDeclarations[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.FunctionDeclaration`)`` 選填。Function tool 類型。要與目前使用者查詢一起傳遞至模型的一或多個函式宣告。Model 可能會決定透過填入來呼叫這些函式的子集 `FunctionCall` 在回應中。使用者應提供一個 `FunctionResponse` 針對下一輪中的每個函式呼叫。根據函式回應，Model 會產生最終回應並回傳給使用者。最多可提供 512 個函式宣告。 |
| `retrieval` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Retrieval`)`` 選填。檢索工具類型。系統一律會執行提供的檢索工具，以取得外部知識來回答提示詞。檢索結果會呈現給模型進行生成。 |
| `googleSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleSearch`)`` 選填。GoogleSearch 工具類型。用於在 Model 中支援 Google Search 的工具。由 Google 提供技術支援。 |
| `googleSearchRetrieval (deprecated)` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleSearchRetrieval`)`` > [!WARNING] > 選填。 `google_search_retrieval` 欄位已淘汰。請改用 `google_search` 請改用。此欄位適用於 Gemini 1.5 模型； `google_search` 用於 Gemini 2.0 及較新模型。選填。由 Google Search 提供的專用檢索工具。 |
| `googleMaps` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.GoogleMaps`)`` 選填。GoogleMaps 工具類型。在 Model 中支援 Google Maps 的工具。 |
| `enterpriseWebSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.EnterpriseWebSearch`)`` 選填。用於支援搜尋公開網頁資料的工具，由 Agent Platform Search 與 Sec4 compliance 提供技術支援。 |
| `codeExecution` | ``object (`CodeExecution`)`` 選填。CodeExecution 工具類型。可讓模型在生成過程中執行程式碼。 |
| `urlContext` | ``object (`UrlContext`)`` 選填。支援 URL 上下文擷取的工具。 |
| `computerUse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.ComputerUse`)`` 選填。支援模型直接與電腦互動的工具。若啟用，會自動填入電腦使用專用的 Function Declarations。 |

### FunctionDeclaration

| JSON 表示法 |
|---|
| ``` { "name": string, "description": string, "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, "parametersJsonSchema": value, "response": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, "responseJsonSchema": value } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。要呼叫的函式名稱。必須以字母或底線開頭。必須是 a-z、A-Z、0-9，或包含底線、點、冒號和連字號，最大長度為 128。 |
| `description` | `string` 選填。函式的描述與用途。Model 會用它來決定如何及是否呼叫函式。 |
| `parameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。以 JSON Schema Object 格式說明此函式的參數。對應 Open API 3.03 Parameter Object。string Key：參數的名稱。參數名稱區分大小寫。Schema Value：定義參數所使用類型的 Schema。若函式沒有參數，則可留空不設定。參數名稱必須以字母或底線開頭，且只能包含 a-z、A-Z、0-9 或底線字元，長度上限為 64。含 1 個必填和 1 個選填參數的範例：type: OBJECT properties: param1: type: STRING param2: type: INTEGER required: - param1 |
| `parametersJsonSchema` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。以 JSON Schema 格式描述函式的參數。結構描述必須描述一個物件，其中屬性為函式的參數。例如：{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] } 此欄位與 `parameters`. |
| `response` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。以 JSON Schema 格式描述此函式的輸出。反映 Open API 3.03 Response Object。Schema 定義用於函式回應值的類型。 |
| `responseJsonSchema` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。以 JSON Schema 格式描述此函式的輸出。由結構定義指定的值就是函式的回應值。此欄位與……互斥 `response`. |

### Schema

| JSON 表示法 |
|---|
| ``` { "type": enum (`Type`), "format": string, "title": string, "description": string, "nullable": boolean, "default": value, "items": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, "minItems": string, "maxItems": string, "enum": [ string ], "properties": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, ... }, "propertyOrdering": [ string ], "required": [ string ], "minProperties": string, "maxProperties": string, "minimum": number, "maximum": number, "minLength": string, "maxLength": string, "pattern": string, "example": value, "anyOf": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) } ], "additionalProperties": value, "ref": string, "defs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, ... } } ``` |

| 欄位 ||
|---|---|
| `type` | ``enum (`Type`)`` 選填。結構定義欄位的資料類型。 |
| `format` | `string` 選填。資料的格式。對於 `NUMBER` type，format 可為 `float` 或 `double`。對於 `INTEGER` type，format 可為 `int32` 或 `int64`。對於 `STRING` type，format 可為 `email`, `byte`, `date`, `date-time`, `password`，以及其他格式，以進一步細化資料類型。 |
| `title` | `string` 選填。結構定義的標題。 |
| `description` | `string` 選填。描述資料。模型會使用此欄位來瞭解結構定義的用途以及如何使用它。最佳做法是在此處為結構定義及其屬性提供清楚且具描述性的說明，而非在提示詞中。 |
| `nullable` | `boolean` 選填。指出此欄位的值是否可以為 null。 |
| `default` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。未指定欄位時要使用的預設值。 |
| `items` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。若 type 為 `ARRAY`, `items` 指定陣列中元素的結構定義。 |
| `minItems` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若 type 為 `ARRAY`, `min_items` 指定陣列中項目的最小數量。 |
| `maxItems` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若 type 為 `ARRAY`, `max_items` 指定陣列中項目的最大數量。 |
| `enum[]` | `string` 選填。欄位的可能值。此欄位可用於將值限制為一組固定值。若要將欄位標記為 enum，請設定 `format` 至 `enum` 並於其中提供可能值的清單 `enum`。例如：1. 定義方向： `{type:STRING, format:enum, enum:["EAST", "NORTH", "SOUTH", "WEST"]}` 2. 若要定義公寓號碼： `{type:INTEGER, format:enum, enum:["101", "201", "301"]}` |
| `properties` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`))`` 選填。若 type 為 `OBJECT`, `properties` 是將屬性名稱對應至物件各屬性 schema 定義的映射。包含一份清單的物件，清單包含 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `propertyOrdering[]` | `string` 選填。在順序有影響時，顯示或使用屬性的順序。這不是 OpenAPI 規格中的標準欄位，但可用來控制屬性的順序。 |
| `required[]` | `string` 選填。若 type 為 `OBJECT`, `required` 列出必須存在的屬性名稱。 |
| `minProperties` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若 type 為 `OBJECT`, `min_properties` 指定可提供的最小屬性數量。 |
| `maxProperties` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若 type 為 `OBJECT`, `max_properties` 指定可提供的最大屬性數量。 |
| `minimum` | `number` 選填。若 type 為 `INTEGER` 或 `NUMBER`, `minimum` 指定允許的最小值。 |
| `maximum` | `number` 選填。若 type 為 `INTEGER` 或 `NUMBER`, `maximum` 指定允許的最大值。 |
| `minLength` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若 type 為 `STRING`, `min_length` 指定字串的最小長度。 |
| `maxLength` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若 type 為 `STRING`, `max_length` 指定字串的最大長度。 |
| `pattern` | `string` 選填。若 type 為 `STRING`, `pattern` 指定字串必須符合的正規表示式。 |
| `example` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。此結構定義的執行個體範例。 |
| `anyOf[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。執行個體必須符合列於下列的任一（一或多個）子結構描述 `any_of`. |
| `additionalProperties` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。若 `type` 為 `OBJECT`，指定如何處理未定義於 `properties`。如果它是布林值 `false`，不允許其他屬性。若其為結構定義，則只要符合該結構定義，就允許其他屬性。 |
| `ref` | `string` 選填。允許參照另一個結構定義，以取代此結構定義。該值必須是結構定義的有效參照，位於 `defs`。例如，下列結構描述定義了對名為「Pet」的結構描述節點之參照：type: object properties: pet: ref: #/defs/Pet defs: Pet: type: object properties: name: type: string 「pet」屬性的值是對名為「Pet」之結構描述節點的參照。詳情請參閱 <https://json-schema.org/understanding-json-schema/structuring> |
| `defs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`))`` 選填。 `defs` 提供結構定義的對應表，可供重複使用 `ref` 在結構定義中的其他位置。僅允許位於結構定義的根層級。包含清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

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
| Union field `source`。檢索的來源。 `source` 只能是下列其中之一： ||
| `vertexAiSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.VertexAISearch`)`` 設定為使用由 Agent Platform Search 提供的資料來源。 |
| `vertexRagStore` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.VertexRagStore`)`` 設定為使用由 Vertex RAG store 提供支援的資料來源。使用者資料會透過 VertexRagDataService 上傳。 |

### VertexAISearch

| JSON 表示法 |
|---|
| ``` { "datastore": string, "engine": string, "maxResults": integer, "filter": string, "dataStoreSpecs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.DataStoreSpec`) } ] } ``` |

| 欄位 ||
|---|---|
| `datastore` | `string` 選填。完整格式的 Agent Platform Search 資料儲存庫資源 ID。格式： `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `engine` | `string` 選填。完整格式的 Agent Platform Search 引擎資源 ID。格式： `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` |
| `maxResults` | `integer` 選填。每次查詢要傳回的搜尋結果數。預設值為 10。允許的最大值為 10。 |
| `filter` | `string` 選填。要傳遞至搜尋 API 的篩選字串。 |
| `dataStoreSpecs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.DataStoreSpec`)`` 定義要搜尋之特定 DataStores 的規格，以及這些資料存放區的設定。僅適用於具有多個資料存放區的 Engines。只有在使用 engine 時才應設定。 |

### DataStoreSpec

| JSON 表示法 |
|---|
| ``` { "dataStore": string, "filter": string } ``` |

| 欄位 ||
|---|---|
| `dataStore` | `string` DataStore 的完整資源名稱，例如格式： `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `filter` | `string` 選填。篩選規格，用於篩選 data_store 欄位所指定資料存放區中的文件。如需篩選的詳細資訊，請參閱 [篩選](https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |

### VertexRagStore

| JSON 表示法 |
|---|
| ``` { "ragCorpora": [ string ], "ragResources": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RagResource`) } ], "ragRetrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RagRetrievalConfig`) }, "storeContext": boolean, // Union field `_similarity_top_k` can be only one of the following: "similarityTopK": integer // End of list of possible types for union field `_similarity_top_k`. // Union field `_vector_distance_threshold` can be only one of the following: "vectorDistanceThreshold": number // End of list of possible types for union field `_vector_distance_threshold`. } ``` |

| 欄位 ||
|---|---|
| `ragCorpora[] (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！選填。已淘汰。請改用 rag_resources。 |
| `ragResources[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RagResource`)`` 選填。rag source 的表示法。它可用於僅指定 corpus 或 ragfiles。目前僅支援一個 corpus 或來自同一個 corpus 的多個檔案。未來我們可能會開放支援多個 corpora。 |
| `ragRetrievalConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RagRetrievalConfig`)`` 選填。Rag 查詢的擷取設定。 |
| `storeContext` | `boolean` 選填。目前僅支援 Gemini Multimodal Live API。在 Gemini Multimodal Live API 中，若 `store_context` bool 已指定時，Gemini 會利用它自動記憶用戶端與 Gemini 之間的互動，並在需要時擷取上下文，以擴增使用者持續進行及未來互動的回應生成。 |
| Union field `_similarity_top_k`. `_similarity_top_k` 只能是下列其中之一： ||
| `similarityTopK (deprecated)` | `integer` > [!WARNING] > 此項目已棄用！選填。要從所選語料庫傳回的前 k 筆結果數量。 |
| Union field `_vector_distance_threshold`. `_vector_distance_threshold` 只能是下列其中之一： ||
| `vectorDistanceThreshold (deprecated)` | `number` > [!WARNING] > 此項目已棄用！選填。僅傳回向量距離小於閾值的結果。 |

### RagResource

| JSON 表示法 |
|---|
| ``` { "ragCorpus": string, "ragFileIds": [ string ] } ``` |

| 欄位 ||
|---|---|
| `ragCorpus` | `string` 選填。RagCorpora 資源名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `ragFileIds[]` | `string` 選填。rag_file_id。檔案應位於 rag_corpus 欄位中所設定的相同 rag_corpus 中。 |

### RagRetrievalConfig

| JSON 表示法 |
|---|
| ``` { "topK": integer, "hybridSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.HybridSearch`) }, "filter": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Filter`) }, "ranking": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Ranking`) } } ``` |

| 欄位 ||
|---|---|
| `topK` | `integer` 選填。要擷取的上下文數量。 |
| `hybridSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.HybridSearch`)`` 選填。Hybrid Search 的設定。 |
| `filter` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Filter`)`` 選填。篩選條件的設定。 |
| `ranking` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.Ranking`)`` 選填。排名與重新排名的設定。|

### HybridSearch

| JSON 表示法 |
|---|
| ``` { // Union field `_alpha` can be only one of the following: "alpha": number // End of list of possible types for union field `_alpha`. } ``` |

| 欄位 ||
|---|---|
| Union field `_alpha`. `_alpha` 只能是下列其中之一： ||
| `alpha` | `number` 選填。Alpha 值控制密集與稀疏向量搜尋結果之間的權重。範圍為 \[0, 1\]，而 0 表示僅進行稀疏向量搜尋，1 表示僅進行密集向量搜尋。預設值為 0.5，會平均平衡稀疏與密集向量搜尋。 |

### Filter

| JSON 表示法 |
|---|
| ``` { "metadataFilter": string, // Union field `vector_db_threshold` can be only one of the following: "vectorDistanceThreshold": number, "vectorSimilarityThreshold": number // End of list of possible types for union field `vector_db_threshold`. } ``` |

| 欄位 ||
|---|---|
| `metadataFilter` | `string` 選填。用於中繼資料篩選的字串。 |
| Union field `vector_db_threshold`。依據向量距離或向量相似度，篩選從 vector DB 擷取的上下文。 `vector_db_threshold` 只能是下列其中之一： ||
| `vectorDistanceThreshold` | `number` 選填。僅傳回向量距離小於閾值的上下文。 |
| `vectorSimilarityThreshold` | `number` 選填。僅傳回向量相似度大於閾值的上下文。 |

### Ranking

| JSON 表示法 |
|---|
| ``` { // Union field `ranking_config` can be only one of the following: "rankService": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RankService`) }, "llmRanker": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.LlmRanker`) } // End of list of possible types for union field `ranking_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `ranking_config`。排名用的設定選項。目前僅支援 Rank Service。 `ranking_config` 只能是下列其中之一： ||
| `rankService` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RankService`)`` 選填。Rank Service 的設定。 |
| `llmRanker` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.LlmRanker`)`` 選填。LlmRanker 的設定。 |

### RankService

| JSON 表示法 |
|---|
| ``` { // Union field `_model_name` can be only one of the following: "modelName": string // End of list of possible types for union field `_model_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_name`. `_model_name` 只能是下列其中之一： ||
| `modelName` | `string` 選填。排名服務的模型名稱。格式： `semantic-ranker-512@latest` |

### LlmRanker

| JSON 表示法 |
|---|
| ``` { // Union field `_model_name` can be only one of the following: "modelName": string // End of list of possible types for union field `_model_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_name`. `_model_name` 只能是下列其中之一： ||
| `modelName` | `string` 選填。用於排序的模型名稱。請參閱 [支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models). |

### GoogleSearch

| JSON 表示法 |
|---|
| ``` { "excludeDomains": [ string ], // Union field `_blocking_confidence` can be only one of the following: "blockingConfidence": enum (`PhishBlockThreshold`) // End of list of possible types for union field `_blocking_confidence`. } ``` |

| 欄位 ||
|---|---|
| `excludeDomains[]` | `string` 選填。要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。範例： \["amazon.com", "facebook.com"\]. |
| Union field `_blocking_confidence`. `_blocking_confidence` 只能是下列其中之一： ||
| `blockingConfidence` | ``enum (`PhishBlockThreshold`)`` 選填。信心等級為所選值且不低於此值的網站，將從搜尋結果中封鎖。 |

### GoogleSearchRetrieval

| JSON 表示法 |
|---|
| ``` { "dynamicRetrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.DynamicRetrievalConfig`) } } ``` |

| 欄位 ||
|---|---|
| `dynamicRetrievalConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.DynamicRetrievalConfig`)`` 指定給定來源的動態檢索設定。 |

### DynamicRetrievalConfig

| JSON 表示法 |
|---|
| ``` { "mode": enum (`Mode`), // Union field `_dynamic_threshold` can be only one of the following: "dynamicThreshold": number // End of list of possible types for union field `_dynamic_threshold`. } ``` |

| 欄位 ||
|---|---|
| `mode` | ``enum (`Mode`)`` 要在動態擷取中使用的預測器模式。 |
| Union field `_dynamic_threshold`. `_dynamic_threshold` 只能是下列其中之一： ||
| `dynamicThreshold` | `number` 選填。動態檢索中使用的閾值。若未設定，則使用系統預設值。 |

### GoogleMaps

| JSON 表示法 |
|---|
| ``` { "enableWidget": boolean } ``` |

| 欄位 ||
|---|---|
| `enableWidget` | `boolean` 選填。若為 true，則在回應中包含小工具上下文 token。 |

### EnterpriseWebSearch

| JSON 表示法 |
|---|
| ``` { "excludeDomains": [ string ], // Union field `_blocking_confidence` can be only one of the following: "blockingConfidence": enum (`PhishBlockThreshold`) // End of list of possible types for union field `_blocking_confidence`. } ``` |

| 欄位 ||
|---|---|
| `excludeDomains[]` | `string` 選填。要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。 |
| Union field `_blocking_confidence`. `_blocking_confidence` 只能是下列其中之一： ||
| `blockingConfidence` | ``enum (`PhishBlockThreshold`)`` 選填。信心等級為所選值且不低於此值的網站，將從搜尋結果中封鎖。 |

### ComputerUse

| JSON 表示法 |
|---|
| ``` { "environment": enum (`Environment`), "excludedPredefinedFunctions": [ string ] } ``` |

| 欄位 ||
|---|---|
| `environment` | ``enum (`Environment`)`` 必填。正在進行作業的環境。 |
| `excludedPredefinedFunctions[]` | `string` 選填。根據預設， [預先定義的函式](https://cloud.google.com/vertex-ai/generative-ai/docs/computer-use#supported-actions) 會包含在最終模型呼叫中。其中部分可以明確排除，避免被自動包含。這可以達成兩個目的：1. 使用更受限／不同的動作空間。2. 改善預先定義函式的定義／指示。 |

### ToolConfig

| JSON 表示法 |
|---|
| ``` { "functionCallingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.FunctionCallingConfig`) }, "retrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RetrievalConfig`) } } ``` |

| 欄位 ||
|---|---|
| `functionCallingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.FunctionCallingConfig`)`` 選填。函式呼叫設定。 |
| `retrievalConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.RetrievalConfig`)`` 選填。檢索設定。 |

### FunctionCallingConfig

| JSON 表示法 |
|---|
| ``` { "mode": enum (`Mode`), "allowedFunctionNames": [ string ], "streamFunctionCallArguments": boolean } ``` |

| 欄位 ||
|---|---|
| `mode` | ``enum (`Mode`)`` 選填。函式呼叫模式。 |
| `allowedFunctionNames[]` | `string` 選填。要呼叫的函式名稱。僅當 Mode 為 ANY 時設定。函式名稱應相符 `FunctionDeclaration.name`。當 mode 設為 ANY 時，模型會從提供的函式名稱集合中預測函式呼叫。 |
| `streamFunctionCallArguments` | `boolean` 選填。當設為 true 時，單一函式呼叫的引數將以多個部分／內容／回應串流輸出。部分參數結果將在 `FunctionCall.partial_args` 欄位。 |

### RetrievalConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_lat_lng` can be only one of the following: "latLng": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.LatLng`) } // End of list of possible types for union field `_lat_lng`. // Union field `_language_code` can be only one of the following: "languageCode": string // End of list of possible types for union field `_language_code`. } ``` |

| 欄位 ||
|---|---|
| Union field `_lat_lng`. `_lat_lng` 只能是下列其中之一： ||
| `latLng` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Input.Schema.LatLng`)`` 使用者的位置。 |
| Union field `_language_code`. `_language_code` 只能是下列其中之一： ||
| `languageCode` | `string` 使用者的語言代碼。|

### LatLng

| JSON 表示法 |
|---|
| ``` { "latitude": number, "longitude": number } ``` |

| 欄位 ||
|---|---|
| `latitude` | `number` 以度數表示的緯度。必須在範圍 \[-90.0, +90.0\]. |
| `longitude` | `number` 以度數表示的經度。必須在範圍 \[-180.0, +180.0\]. |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### SafetySetting

| JSON 表示法 |
|---|
| ``` { "category": enum (`HarmCategory`), "threshold": enum (`HarmBlockThreshold`), "method": enum (`HarmBlockMethod`) } ``` |

| 欄位 ||
|---|---|
| `category` | ``enum (`HarmCategory`)`` 必填。要封鎖的危害類別。 |
| `threshold` | ``enum (`HarmBlockThreshold`)`` 必填。封鎖內容的閾值。若有有害機率超過此閾值，內容將被封鎖。 |
| `method` | ``enum (`HarmBlockMethod`)`` 選填。封鎖內容的方法。若未指定，預設行為是使用機率分數。 |

### ModelArmorConfig

| JSON 表示法 |
|---|
| ``` { "promptTemplateName": string, "responseTemplateName": string } ``` |

| 欄位 ||
|---|---|
| `promptTemplateName` | `string` 選填。要用於提示詞篩選的 Model Armor 範本資源名稱。Model Armor 範本是一組自訂篩選器與閾值，用來定義 Model Armor 如何篩選內容。若指定，Model Armor 會使用此範本，在提示詞傳送給模型之前，檢查使用者的提示詞是否有安全與資訊安全風險。名稱的格式必須為 `projects/{project}/locations/{location}/templates/{template}`. |
| `responseTemplateName` | `string` 選填。用於回應篩選之 Model Armor 範本的資源名稱。Model Armor 範本是一組自訂篩選器與閾值，用於定義 Model Armor 如何篩選內容。若已指定，Model Armor 會使用此範本，在將模型回應傳回給使用者之前，檢查其安全性與安全風險。名稱必須採用下列格式 `projects/{project}/locations/{location}/templates/{template}`. |

### GenerationConfig

| JSON 表示法 |
|---|
| ``` { "stopSequences": [ string ], "responseMimeType": string, "responseModalities": [ enum (`Modality`) ], "thinkingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ThinkingConfig`) }, "modelConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ModelConfig`) }, // Union field `_temperature` can be only one of the following: "temperature": number // End of list of possible types for union field `_temperature`. // Union field `_top_p` can be only one of the following: "topP": number // End of list of possible types for union field `_top_p`. // Union field `_top_k` can be only one of the following: "topK": number // End of list of possible types for union field `_top_k`. // Union field `_candidate_count` can be only one of the following: "candidateCount": integer // End of list of possible types for union field `_candidate_count`. // Union field `_max_output_tokens` can be only one of the following: "maxOutputTokens": integer // End of list of possible types for union field `_max_output_tokens`. // Union field `_response_logprobs` can be only one of the following: "responseLogprobs": boolean // End of list of possible types for union field `_response_logprobs`. // Union field `_logprobs` can be only one of the following: "logprobs": integer // End of list of possible types for union field `_logprobs`. // Union field `_presence_penalty` can be only one of the following: "presencePenalty": number // End of list of possible types for union field `_presence_penalty`. // Union field `_frequency_penalty` can be only one of the following: "frequencyPenalty": number // End of list of possible types for union field `_frequency_penalty`. // Union field `_seed` can be only one of the following: "seed": integer // End of list of possible types for union field `_seed`. // Union field `_response_schema` can be only one of the following: "responseSchema": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) } // End of list of possible types for union field `_response_schema`. // Union field `_response_json_schema` can be only one of the following: "responseJsonSchema": value // End of list of possible types for union field `_response_json_schema`. // Union field `_routing_config` can be only one of the following: "routingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RoutingConfig`) } // End of list of possible types for union field `_routing_config`. // Union field `_audio_timestamp` can be only one of the following: "audioTimestamp": boolean // End of list of possible types for union field `_audio_timestamp`. // Union field `_media_resolution` can be only one of the following: "mediaResolution": enum (`MediaResolution`) // End of list of possible types for union field `_media_resolution`. // Union field `_speech_config` can be only one of the following: "speechConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SpeechConfig`) } // End of list of possible types for union field `_speech_config`. // Union field `_enable_affective_dialog` can be only one of the following: "enableAffectiveDialog": boolean // End of list of possible types for union field `_enable_affective_dialog`. // Union field `_image_config` can be only one of the following: "imageConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageConfig`) } // End of list of possible types for union field `_image_config`. } ``` |

| 欄位 ||
|---|---|
| `stopSequences[]` | `string` 選填。一組字元序列，可阻止模型產生更多 tokens。若產生停止序列，輸出將在該點結束。這有助於控制輸出的長度與結構。例如，您可以使用 \["\\n", "###"\] 在新行或特定標記處停止生成。 |
| `responseMimeType` | `string` 選填。回應的 IANA 標準 MIME 類型。模型將產生符合此 MIME 類型的輸出。支援的值包括 'text/plain'（預設）與 'application/json'。模型需要透過提示詞要求輸出適當的回應類型，否則行為未定義。 |
| `responseModalities[]` | ``enum (`Modality`)`` 選填。回應的模態。模型會產生包含所有指定模態的回應。例如，若此項設為 `[TEXT, IMAGE]`，回應將同時包含文字與圖片。 |
| `thinkingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ThinkingConfig`)`` 選填。思考功能的設定。若為不支援思考的模型設定此欄位，將會傳回錯誤。 |
| `modelConfig (deprecated)` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ModelConfig`)`` > [!WARNING] > 選填。 `model_config` 欄位已淘汰，且不再支援。請使用 `routing_config` 改為。選填。模型選擇的設定。|
| Union field `_temperature`. `_temperature` 只能是下列其中之一： ||
| `temperature` | `number` 選填。控制輸出的隨機性。較高的 temperature 會產生更有創意且更多樣的回應；較低的 temperature 則讓輸出更可預測且更聚焦。有效範圍為 (0.0, 2.0]。 |
| Union field `_top_p`. `_top_p` 只能是下列其中之一： ||
| `topP` | `number` 選填。指定 nucleus sampling 閾值。模型只考慮累積機率至少達到的最小 token 集合 `top_p`。這有助於產生更多樣化且重複性更低的回應。例如，一個 `top_p` 0.9 表示模型會考量 token，直到可從中選取的 token 累積機率達到 0.9。建議調整 temperature 或 `top_p`，但不能同時使用兩者。 |
| Union field `_top_k`. `_top_k` 只能是下列其中之一： ||
| `topK` | `number` 選填。指定 top-k 取樣閾值。模型僅考慮最可能的前 k 個 token 作為下一個 token。這有助於產生更連貫且隨機性較低的文字。例如，a `top_k` 40 表示模型會從最可能的 40 個單字中選擇下一個單字。 |
| Union field `_candidate_count`. `_candidate_count` 只能是下列其中之一： ||
| `candidateCount` | `integer` 選填。要產生的候選回應數量。較高的 `candidate_count` 可以提供更多選項供選擇，但也會耗用更多資源。這有助於產生多樣化的回應並選出最佳者。 |
| Union field `_max_output_tokens`. `_max_output_tokens` 只能是下列其中之一： ||
| `maxOutputTokens` | `integer` 選填。要在回應中產生的 token 數量上限。一個 token 約為四個字元。預設值依模型而異。此參數可用於控制產生文字的長度，並避免回應過長。 |
| Union field `_response_logprobs`. `_response_logprobs` 只能是下列其中之一： ||
| `responseLogprobs` | `boolean` 選填。若設為 true，會傳回輸出 token 的對數機率。對數機率是 token 出現在輸出中的機率的對數。對數機率越高，表示該 token 越可能被生成。這可用於分析模型對其自身輸出的信心程度，以及進行除錯。 |
| Union field `_logprobs`. `_logprobs` 只能是下列其中之一： ||
| `logprobs` | `integer` 選填。要為每個 token 傳回的 top log probabilities 數量。這可用於查看指定位置還有哪些其他 token 被視為可能的候選項。較高的值會傳回更多選項，但也會增加回應的大小。 |
| Union field `_presence_penalty`. `_presence_penalty` 只能是下列其中之一： ||
| `presencePenalty` | `number` 選填。對已出現在生成文字中的 token 進行懲罰。正值會鼓勵模型生成更多樣且較不重複的文字。有效值的範圍可從 \[-2.0, 2.0\]. |
| Union field `_frequency_penalty`. `_frequency_penalty` 只能是下列其中之一： ||
| `frequencyPenalty` | `number` 選填。依據 token 在生成文字中的頻率對其進行懲罰。正值有助於減少字詞與片語的重複。有效值範圍可從 \[-2.0, 2.0\]. |
| Union field `_seed`. `_seed` 只能是下列其中之一： ||
| `seed` | `integer` 選填。隨機數字產生器的種子。藉由設定種子，您可以讓模型的輸出大致上具確定性。對於指定的提示詞與參數（例如 temperature、top_p 等），模型每次都會產生相同的回應。不過，這並非保證絕對具確定性的行為。這與類似下列的參數不同 `temperature`，其控制隨機性的*程度*。 `seed` 確保模型所做的「random」選擇在每次執行時都相同，這對於測試及確保可重現的結果至關重要。 |
| Union field `_response_schema`. `_response_schema` 只能是下列其中之一： ||
| `responseSchema` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。可讓您指定模型回應的結構定義，確保輸出符合特定結構。這適用於產生 JSON 等結構化資料。結構定義是……的子集 [OpenAPI 3.0 結構描述物件](https://spec.openapis.org/oas/v3.0.3#schema) 物件。設定此欄位時，您也必須設定 `response_mime_type` 至 `application/json`. |
| Union field `_response_json_schema`. `_response_json_schema` 只能是下列其中之一： ||
| `responseJsonSchema` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。當此欄位設定時， `response_schema` 必須省略，且 `response_mime_type` 必須設為 `application/json`. |
| Union field `_routing_config`. `_routing_config` 只能是下列其中之一： ||
| `routingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RoutingConfig`)`` 選填。路由設定。 |
| Union field `_audio_timestamp`. `_audio_timestamp` 只能是下列其中之一： ||
| `audioTimestamp` | `boolean` 選填。若啟用，音訊時間戳記將包含在傳送至模型的請求中。這對於在回應中將音訊與其他模態同步可能很有用。 |
| Union field `_media_resolution`. `_media_resolution` 只能是下列其中之一： ||
| `mediaResolution` | ``enum (`MediaResolution`)`` 選填。取樣輸入媒體內容時的 token 解析度。此解析度用於控制回應品質與表示媒體所用 token 數量之間的取捨。較高的解析度可讓模型感知更多細節，這可能產生更細緻的回應，但也會使用更多 token。這不會影響傳送給模型的影像尺寸。 |
| Union field `_speech_config`. `_speech_config` 只能是下列其中之一： ||
| `speechConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SpeechConfig`)`` 選填。語音生成的設定。 |
| Union field `_enable_affective_dialog`. `_enable_affective_dialog` 只能是下列其中之一： ||
| `enableAffectiveDialog` | `boolean` 選填。如果啟用，模型會偵測情緒並據此調整其回應。例如，如果模型偵測到使用者感到挫折，可能會提供更具同理心的回應。 |
| Union field `_image_config`. `_image_config` 只能是下列其中之一： ||
| `imageConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageConfig`)`` 選填。影像生成功能的設定。|

### RoutingConfig

| JSON 表示法 |
|---|
| ``` { // Union field `routing_config` can be only one of the following: "autoMode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.AutoRoutingMode`) }, "manualMode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ManualRoutingMode`) } // End of list of possible types for union field `routing_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `routing_config`。請求的路由模式。 `routing_config` 只能是下列其中之一： ||
| `autoMode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.AutoRoutingMode`)`` 在此模式下，模型會根據請求的內容自動選取。 |
| `manualMode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ManualRoutingMode`)`` 在此模式下，模型會以手動方式指定。 |

### AutoRoutingMode

| JSON 表示法 |
|---|
| ``` { // Union field `_model_routing_preference` can be only one of the following: "modelRoutingPreference": enum (`ModelRoutingPreference`) // End of list of possible types for union field `_model_routing_preference`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_routing_preference`. `_model_routing_preference` 只能是下列其中之一： ||
| `modelRoutingPreference` | ``enum (`ModelRoutingPreference`)`` 模型路由偏好設定。 |

### ManualRoutingMode

| JSON 表示法 |
|---|
| ``` { // Union field `_model_name` can be only one of the following: "modelName": string // End of list of possible types for union field `_model_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_name`. `_model_name` 只能是下列其中之一： ||
| `modelName` | `string` 要使用之模型的名稱。僅接受公開的 LLM 模型。 |

### SpeechConfig

| JSON 表示法 |
|---|
| ``` { "voiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`) }, "languageCode": string, "multiSpeakerVoiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MultiSpeakerVoiceConfig`) } } ``` |

| 欄位 ||
|---|---|
| `voiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`)`` 要使用的語音設定。 |
| `languageCode` | `string` 選填。語音合成所用的語言代碼（ISO 639-1）。 |
| `multiSpeakerVoiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MultiSpeakerVoiceConfig`)`` 多說話者文字轉語音請求的設定。此欄位與……互斥 `voice_config`. |

### VoiceConfig

| JSON 表示法 |
|---|
| ``` { // Union field `voice_config` can be only one of the following: "prebuiltVoiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PrebuiltVoiceConfig`) }, "replicatedVoiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ReplicatedVoiceConfig`) } // End of list of possible types for union field `voice_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `voice_config`。要使用的說話者設定。 `voice_config` 只能是下列其中之一： ||
| `prebuiltVoiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PrebuiltVoiceConfig`)`` 預建語音的設定。|
| `replicatedVoiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ReplicatedVoiceConfig`)`` 選填。複製語音的設定。這可讓使用者從音訊樣本複製語音。 |

### PrebuiltVoiceConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_voice_name` can be only one of the following: "voiceName": string // End of list of possible types for union field `_voice_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_voice_name`. `_voice_name` 只能是下列其中之一： ||
| `voiceName` | `string` 要使用的預建語音名稱。 |

### ReplicatedVoiceConfig

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "voiceSampleAudio": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 選填。語音樣本的 MIME 類型。目前唯一支援的值是 `audio/wav`。這代表 16 位元帶正負號小端序 wav 資料，取樣率為 24kHz。 `mime_type` 將預設為 `audio/wav` 未設定時。 |
| `voiceSampleAudio` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。自訂語音的樣本。以 Base64 編碼的字串。 |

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
| `speaker` | `string` 必填。說話者的名稱。此名稱應與提示詞中使用的說話者名稱相同。 |
| `voiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`)`` 必填。此講者語音的設定。 |

### ThinkingConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_include_thoughts` can be only one of the following: "includeThoughts": boolean // End of list of possible types for union field `_include_thoughts`. // Union field `_thinking_budget` can be only one of the following: "thinkingBudget": integer // End of list of possible types for union field `_thinking_budget`. // Union field `_thinking_level` can be only one of the following: "thinkingLevel": enum (`ThinkingLevel`) // End of list of possible types for union field `_thinking_level`. } ``` |

| 欄位 ||
|---|---|
| Union field `_include_thoughts`. `_include_thoughts` 只能是下列其中之一： ||
| `includeThoughts` | `boolean` 選填。若為 true，模型會在回應中包含其 thoughts。「thoughts」是模型為了得出最終回應所採取的中間步驟。它們可讓人深入瞭解模型的推理程序，並有助於偵錯。若此項為 true，則只有在可用時才會傳回 thoughts。 |
| Union field `_thinking_budget`. `_thinking_budget` 只能是下列其中之一： ||
| `thinkingBudget` | `integer` 選填。模型思考程序的 token 預算。模型將盡最大努力維持在此預算內。這可用於控制回應品質與延遲之間的取捨。 |
| Union field `_thinking_level`. `_thinking_level` 只能是下列其中之一： ||
| `thinkingLevel` | ``enum (`ThinkingLevel`)`` 選填。模型應產生的思考 token 數量。 |

### ModelConfig

| JSON 表示法 |
|---|
| ``` { "featureSelectionPreference": enum (`FeatureSelectionPreference`) } ``` |

| 欄位 ||
|---|---|
| `featureSelectionPreference` | ``enum (`FeatureSelectionPreference`)`` 必填。特徵選取偏好。 |

### ImageConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_image_output_options` can be only one of the following: "imageOutputOptions": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageOutputOptions`) } // End of list of possible types for union field `_image_output_options`. // Union field `_aspect_ratio` can be only one of the following: "aspectRatio": string // End of list of possible types for union field `_aspect_ratio`. // Union field `_person_generation` can be only one of the following: "personGeneration": enum (`PersonGeneration`) // End of list of possible types for union field `_person_generation`. // Union field `_image_size` can be only one of the following: "imageSize": string // End of list of possible types for union field `_image_size`. } ``` |

| 欄位 ||
|---|---|
| Union field `_image_output_options`. `_image_output_options` 只能是下列其中之一： ||
| `imageOutputOptions` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageOutputOptions`)`` 選填。所生成圖片的影像輸出格式。 |
| Union field `_aspect_ratio`. `_aspect_ratio` 只能是下列其中之一： ||
| `aspectRatio` | `string` 選填。產生影像所需的長寬比。支援下列長寬比：「1:1」「2:3」、「3:2」「3:4」、「4:3」「4:5」、「5:4」「9:16」、「16:9」「21:9」 |
| Union field `_person_generation`. `_person_generation` 只能是下列其中之一： ||
| `personGeneration` | ``enum (`PersonGeneration`)`` 選填。控制模型是否能生成人物。 |
| Union field `_image_size`. `_image_size` 只能是下列其中之一： ||
| `imageSize` | `string` 選填。指定生成圖片的大小。支援的值為 `1K`, `2K`, `4K`。若未指定，模型將使用預設值 `1K`. |

### ImageOutputOptions

| JSON 表示法 |
|---|
| ``` { // Union field `_mime_type` can be only one of the following: "mimeType": string // End of list of possible types for union field `_mime_type`. // Union field `_compression_quality` can be only one of the following: "compressionQuality": integer // End of list of possible types for union field `_compression_quality`. } ``` |

| 欄位 ||
|---|---|
| Union field `_mime_type`. `_mime_type` 只能是下列其中之一： ||
| `mimeType` | `string` 選填。輸出應儲存成的圖片格式。 |
| Union field `_compression_quality`. `_compression_quality` 只能是下列其中之一： ||
| `compressionQuality` | `integer` 選填。輸出圖片的壓縮品質。 |

## 輸出結構描述

的回應訊息 \[PredictionService.GenerateContent\].

### GenerateContentResponse

| JSON 表示法 |
|---|
| ``` { "candidates": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Candidate`) } ], "modelVersion": string, "createTime": string, "responseId": string, "promptFeedback": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.PromptFeedback`) }, "usageMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.UsageMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `candidates[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Candidate`)`` 僅供輸出。產生的候選項目。 |
| `modelVersion` | `string` 僅供輸出。用於產生回應的模型版本。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。對伺服器發出請求時的時間戳記。使用 RFC 3339，產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的偏移量。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `responseId` | `string` 僅供輸出。response_id 用於識別每個回應。它是 event_id 的編碼。 |
| `promptFeedback` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.PromptFeedback`)`` 僅供輸出。請求中所傳送提示詞的內容篩選結果。注意：僅在第一個串流區塊中傳送。僅會在因內容違規而未產生任何候選項目時發生。 |
| `usageMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.UsageMetadata`)`` 關於回應的使用量中繼資料。 |

### Candidate

| JSON 表示法 |
|---|
| ``` { "index": integer, "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`) }, "avgLogprobs": number, "logprobsResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.LogprobsResult`) }, "finishReason": enum (`FinishReason`), "safetyRatings": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.SafetyRating`) } ], "citationMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.CitationMetadata`) }, "groundingMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.GroundingMetadata`) }, "urlContextMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.UrlContextMetadata`) }, // Union field `_finish_message` can be only one of the following: "finishMessage": string // End of list of possible types for union field `_finish_message`. } ``` |

| 欄位 ||
|---|---|
| `index` | `integer` 僅供輸出。此候選項目在生成回應清單中的索引（從 0 開始）。這有助於區分多個候選項目，當 `candidate_count` \> 1. |
| `content` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`)`` 僅供輸出。候選項目的內容。 |
| `avgLogprobs` | `number` 僅供輸出。此候選項中 tokens 的平均對數機率。這是長度正規化分數，可用於比較不同長度候選項的品質。平均對數機率越高，表示回應更有信心且更連貫。 |
| `logprobsResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.LogprobsResult`)`` 僅供輸出。此候選項目中 token 的詳細對數機率資訊。這有助於偵錯、了解模型不確定性，以及找出潛在的「幻覺」。 |
| `finishReason` | ``enum (`FinishReason`)`` 僅供輸出。模型停止產生 tokens 的原因。若為空，表示模型尚未停止產生。 |
| `safetyRatings[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.SafetyRating`)`` 僅供輸出。回應候選項目安全性評分的清單。每個類別最多有一個評分。 |
| `citationMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.CitationMetadata`)`` 僅供輸出。適用於所產生內容的引用集合。 |
| `groundingMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.GroundingMetadata`)`` 僅供輸出。啟用接地時傳回的中繼資料。其中包含用於對生成的內容進行接地的來源。 |
| `urlContextMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.UrlContextMetadata`)`` 僅供輸出。模型使用該……時傳回的中繼資料 `url_context` 工具，用來從使用者提供的 URL 取得資訊。 |
| Union field `_finish_message`. `_finish_message` 只能是下列其中之一： ||
| `finishMessage` | `string` 僅供輸出。更詳細描述模型停止產生 tokens 的原因。此欄位僅在 `finish_reason` 已設定。 |

### Content

| JSON 表示法 |
|---|
| ``` { "role": string, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Part`) } ] } ``` |

| 欄位 ||
|---|---|
| `role` | `string` 選填。內容的產生者。必須是 'user' 或 'model'。若未設定，服務會預設為 'user'。 |
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Part`)`` 必填。清單，內含 `Part` 組成單一訊息的物件。訊息的不同部分可以具有不同的 MIME 類型。一個 `Content` 訊息必須至少有一個 `Part`. |

### Part

| JSON 表示法 |
|---|
| ``` { "thought": boolean, "thoughtSignature": string, "mediaResolution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MediaResolution`) }, // Union field `data` can be only one of the following: "text": string, "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Blob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FileData`) }, "functionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionCall`) }, "functionResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponse`) }, "executableCode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExecutableCode`) }, "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CodeExecutionResult`) } // End of list of possible types for union field `data`. // Union field `metadata` can be only one of the following: "videoMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VideoMetadata`) } // End of list of possible types for union field `metadata`. } ``` |

| 欄位 ||
|---|---|
| `thought` | `boolean` 選填。表示是否 `part` 代表模型的思考流程或推理。 |
| `thoughtSignature` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。thought 的不透明簽章，以便在後續請求中重複使用。base64 編碼字串。 |
| `mediaResolution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MediaResolution`)`` 每部分媒體解析度。輸入媒體的媒體解析度。 |
| Union field `data`. `data` 只能是下列其中之一： ||
| `text` | `string` 選填。part 的文字內容。從 VSCode Gemini Code Assist 擴充功能傳送時，對 @mentioned 項目的參照會轉換為 markdown 粗體文字。例如 `@my-repo` 將轉換為並傳送為 `**my-repo**` 由 IDE 代理程式。 |
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Blob`)`` 選填。此部分的內嵌資料內容。這可用於在請求中包含圖片、音訊或影片。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FileData`)`` 選填。此 part 的 URI 型資料。這可用於包含來自 Google Cloud Storage 的檔案。 |
| `functionCall` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionCall`)`` 選填。從模型傳回的預測函式呼叫。其中包含要呼叫的函式名稱，以及要傳遞至該函式的引數。 |
| `functionResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponse`)`` 選填。函式呼叫的結果。此結果用於向模型提供其所預測的函式呼叫結果。 |
| `executableCode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExecutableCode`)`` 選填。模型產生且預期要執行的程式碼。 |
| `codeExecutionResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CodeExecutionResult`)`` 選填。執行……的結果 `ExecutableCode`. |
| Union field `metadata`. `metadata` 只能是下列其中之一： ||
| `videoMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VideoMetadata`)`` 選填。影片中繼資料。只有在影片資料以 inline_data 或 file_data 呈現時，才應指定此中繼資料。 |

### Blob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。資料的原始位元組。base64 編碼字串。 |
| `displayName` | `string` 選填。blob 的顯示名稱。用於提供標籤或檔名，以區分 blob。此欄位僅會傳回於 `PromptMessage` 用於提示詞管理。在 Gemini 呼叫中，僅當伺服器端工具（`code_execution`, `google_search`，和 `url_context`）已啟用。 |

### FileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string` 必填。Google Cloud Storage 中檔案的 URI。 |
| `displayName` | `string` 選填。檔案的顯示名稱。用於提供標籤或檔名，以區分檔案。此欄位僅會傳回於 `PromptMessage` 用於提示詞管理。在 Gemini 呼叫中，僅當伺服器端工具（`code_execution`, `google_search`，和 `url_context`）已啟用。 |

### FunctionCall

| JSON 表示法 |
|---|
| ``` { "id": string, "name": string, "args": { object }, "partialArgs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PartialArg`) } ], "willContinue": boolean } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 選填。函式呼叫的唯一 ID。若有填入，則用戶端要執行 `function_call` 並傳回具有相符……的回應 `id`. |
| `name` | `string` 選填。要呼叫的函式名稱。符合 `FunctionDeclaration.name`. |
| `args` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。以 JSON 物件格式表示的函式參數與值。請參閱 `FunctionDeclaration.parameters` ，取得參數詳細資訊。 |
| `partialArgs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PartialArg`)`` 選填。函式呼叫的部分引數值。若提供，代表以增量方式串流的引數/欄位。 |
| `willContinue` | `boolean` 選填。這是否為 FunctionCall 的最後部分。若為 true，預期會接著出現目前 FunctionCall 的另一個部分訊息。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態型別值的無序映射。物件包含一列 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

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
| Union field `kind`。值的種類。 `kind` 只能是下列其中之一： ||
| `nullValue` | `null` 代表 JSON `null`. |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（`true` 或 `false` JSON 中的常值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### PartialArg

| JSON 表示法 |
|---|
| ``` { "jsonPath": string, "willContinue": boolean, // Union field `delta` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean // End of list of possible types for union field `delta`. } ``` |

| 欄位 ||
|---|---|
| `jsonPath` | `string` 必填。指向正在串流之引數的 JSON Path（RFC 9535）。 <https://datatracker.ietf.org/doc/html/rfc9535>. 例如 "$.foo.bar\[0\].data". |
| `willContinue` | `boolean` 選填。指出這是否不是同一 json_path 的最後一部分。若為 true，預期會接著出現另一個針對目前 json_path 的 PartialArg 訊息。 |
| Union field `delta`。正在串流的欄位值差異。 `delta` 只能是下列其中之一： ||
| `nullValue` | `null` 選填。表示 null 值。 |
| `numberValue` | `number` 選填。表示 double 值。 |
| `stringValue` | `string` 選填。表示字串值。 |
| `boolValue` | `boolean` 選填。表示布林值。 |

### FunctionResponse

| JSON 表示法 |
|---|
| ``` { "id": string, "name": string, "response": { object }, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponsePart`) } ] } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 選填。此回應所針對的函式呼叫 ID。由用戶端填入，以對應相符的函式呼叫 `id`. |
| `name` | `string` 必填。要呼叫的函式名稱。符合 `FunctionDeclaration.name` 與 `FunctionCall.name`. |
| `response` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 必填。函式回應採用 JSON 物件格式。使用「output」鍵指定函式輸出，並使用「error」鍵指定錯誤詳細資料（若有）。若未指定「output」與「error」鍵，則整個「response」會視為函式輸出。 |
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponsePart`)`` 選填。已排序 `Parts` 構成函式回應的內容。各部分可能具有不同的 IANA MIME 類型。 |

### FunctionResponsePart

| JSON 表示法 |
|---|
| ``` { // Union field `data` can be only one of the following: "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseBlob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseFileData`) } // End of list of possible types for union field `data`. } ``` |

| 欄位 ||
|---|---|
| Union field `data`。函式回應部分的資料。 `data` 只能是下列其中之一： ||
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseBlob`)`` 內嵌媒體位元組。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseFileData`)`` 以 URI 為基礎的資料。 |

### FunctionResponseBlob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。原始位元組。base64 編碼的字串。 |
| `displayName` | `string` 選填。blob 的顯示名稱。用於提供標籤或檔名，以區分 blob。此欄位僅在 PromptMessage 中針對提示詞管理傳回。目前僅在啟用伺服器端工具（code_execution、google_search 和 url_context）時，用於 Gemini GenerateContent 呼叫。 |

### FunctionResponseFileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string` 必填。URI。 |
| `displayName` | `string` 選填。檔案資料的顯示名稱。用於提供標籤或檔名，以區分不同的檔案資料。此欄位僅會在供提示詞管理使用的 PromptMessage 中傳回。目前僅在啟用伺服器端工具（code_execution、google_search 和 url_context）時，才會用於 Gemini GenerateContent 呼叫。 |

### ExecutableCode

| JSON 表示法 |
|---|
| ``` { "language": enum (`Language`), "code": string } ``` |

| 欄位 ||
|---|---|
| `language` | ``enum (`Language`)`` 必填。程式語言 `code`. |
| `code` | `string` 必填。要執行的程式碼。 |

### CodeExecutionResult

| JSON 表示法 |
|---|
| ``` { "outcome": enum (`Outcome`), "output": string } ``` |

| 欄位 ||
|---|---|
| `outcome` | ``enum (`Outcome`)`` 必填。程式碼執行結果。 |
| `output` | `string` 選填。程式碼執行成功時包含 stdout，否則包含 stderr 或其他說明。 |

### VideoMetadata

| JSON 表示法 |
|---|
| ``` { "startOffset": string, "endOffset": string, "fps": number } ``` |

| 欄位 ||
|---|---|
| `startOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的開始位移。持續時間以秒為單位，最多九位小數，結尾為 '`s`」。範例： `"3.5s"`. |
| `endOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的結束位移。持續時間以秒為單位，最多九位小數，結尾為 '`s`」。範例： `"3.5s"`. |
| `fps` | `number` 選填。傳送給模型的影片影格率。若未指定，預設值為 1.0。有效範圍為 (0.0, 24.0]。 |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 到 +315,576,000,000（含）之間。附註：這些界限的計算方式為：60 秒/分 \* 60 分/小時 \* 24 小時/日 \* 365.25 日/年 \* 10000 年 |
| `nanos` | `integer` 時間範圍中以奈秒解析度表示、帶正負號的秒數分數。小於一秒的持續時間會以 0 表示 `seconds` 欄位，以及正或負的 `nanos` 欄位。對於一秒或更長的持續時間，非零值用於 `nanos` 欄位必須與該 `seconds` 欄位。必須介於 -999,999,999 到 +999,999,999（含）之間。 |

### MediaResolution

| JSON 表示法 |
|---|
| ``` { // Union field `value` can be only one of the following: "level": enum (`Level`) // End of list of possible types for union field `value`. } ``` |

| 欄位 ||
|---|---|
| Union field `value`. `value` 只能是下列其中之一： ||
| `level` | ``enum (`Level`)`` 用於指定媒體的 tokenization 品質。 |

### LogprobsResult

| JSON 表示法 |
|---|
| ``` { "topCandidates": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.TopCandidates`) } ], "chosenCandidates": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Candidate_1`) } ] } ``` |

| 欄位 ||
|---|---|
| `topCandidates[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.TopCandidates`)`` 每個解碼步驟中排名最高的候選 token 清單。此清單的長度等於解碼步驟的總數。 |
| `chosenCandidates[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Candidate_1`)`` 每個解碼步驟中所選候選 token 的清單。此清單的長度等於解碼步驟的總數。請注意，所選候選可能不在 `top_candidates`. |

### TopCandidates

| JSON 表示法 |
|---|
| ``` { "candidates": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Candidate_1`) } ] } ``` |

| 欄位 ||
|---|---|
| `candidates[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Candidate_1`)`` 候選 token 的清單，依對數機率遞減排序。 |

### Candidate

| JSON 表示法 |
|---|
| ``` { // Union field `_token` can be only one of the following: "token": string // End of list of possible types for union field `_token`. // Union field `_token_id` can be only one of the following: "tokenId": integer // End of list of possible types for union field `_token_id`. // Union field `_log_probability` can be only one of the following: "logProbability": number // End of list of possible types for union field `_log_probability`. } ``` |

| 欄位 ||
|---|---|
| Union field `_token`. `_token` 只能是下列其中之一： ||
| `token` | `string` token 的字串表示法。 |
| Union field `_token_id`. `_token_id` 只能是下列其中之一： ||
| `tokenId` | `integer` token 的數值 ID。雖然 `token` 欄位提供該 token 的字串表示法，該 `token_id` 是模型內部使用的數值表示法。這對想要根據模型詞彙表建置自訂邏輯的開發人員很有用。 |
| Union field `_log_probability`. `_log_probability` 只能是下列其中之一： ||
| `logProbability` | `number` 此 token 的對數機率。數值越高表示模型對此 token 更有信心。對數機率可用於評估不同 token 的相對可能性，並識別模型何時不確定。 |

### SafetyRating

| JSON 表示法 |
|---|
| ``` { "category": enum (`HarmCategory`), "probability": enum (`HarmProbability`), "probabilityScore": number, "severity": enum (`HarmSeverity`), "severityScore": number, "blocked": boolean, "overwrittenThreshold": enum (`HarmBlockThreshold`) } ``` |

| 欄位 ||
|---|---|
| `category` | ``enum (`HarmCategory`)`` 僅供輸出。此評分的危害類別。 |
| `probability` | ``enum (`HarmProbability`)`` 僅供輸出。此類別的傷害機率。 |
| `probabilityScore` | `number` 僅供輸出。此類別的傷害機率分數。 |
| `severity` | ``enum (`HarmSeverity`)`` 僅供輸出。此類別的傷害嚴重程度。 |
| `severityScore` | `number` 僅供輸出。此類別的傷害嚴重程度分數。 |
| `blocked` | `boolean` 僅供輸出。指出內容是否因此評分而遭到封鎖。 |
| `overwrittenThreshold` | ``enum (`HarmBlockThreshold`)`` 僅供輸出。Gemini 2.0 image out 的安全類別覆寫閾值。若在輸出圖片中偵測到未成年人，且使用者設定較低的閾值，則會覆寫每個安全類別的閾值。 |

### CitationMetadata

| JSON 表示法 |
|---|
| ``` { "citations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Citation`) } ] } ``` |

| 欄位 ||
|---|---|
| `citations[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Citation`)`` 僅供輸出。內容的引用清單。 |

### Citation

| JSON 表示法 |
|---|
| ``` { "startIndex": integer, "endIndex": integer, "uri": string, "title": string, "license": string, "publicationDate": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Date`) } } ``` |

| 欄位 ||
|---|---|
| `startIndex` | `integer` 僅供輸出。內容中引文的起始索引。 |
| `endIndex` | `integer` 僅供輸出。內容中引文的結束索引。 |
| `uri` | `string` 僅供輸出。引用來源的 URI。 |
| `title` | `string` 僅供輸出。引用來源的標題。 |
| `license` | `string` 僅供輸出。引用來源的授權。 |
| `publicationDate` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Date`)`` 僅供輸出。引文來源的發布日期。 |

### Date

| JSON 表示法 |
|---|
| ``` { "year": integer, "month": integer, "day": integer } ``` |

| 欄位 ||
|---|---|
| `year` | `integer` 日期的年份。必須介於 1 到 9999，或為 0 以指定沒有年份的日期。 |
| `month` | `integer` 一年中的月份。必須介於 1 到 12，或為 0 以指定不含月與日的年份。 |
| `day` | `integer` 月份中的日。必須介於 1 到 31，且對該年份與月份有效；或為 0，用以僅指定年份，或指定日不具意義的年份與月份。 |

### GroundingMetadata

| JSON 表示法 |
|---|
| ``` { "webSearchQueries": [ string ], "imageSearchQueries": [ string ], "retrievalQueries": [ string ], "groundingChunks": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.GroundingChunk`) } ], "groundingSupports": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.GroundingSupport`) } ], "sourceFlaggingUris": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.SourceFlaggingUri`) } ], // Union field `_search_entry_point` can be only one of the following: "searchEntryPoint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.SearchEntryPoint`) } // End of list of possible types for union field `_search_entry_point`. // Union field `_retrieval_metadata` can be only one of the following: "retrievalMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.RetrievalMetadata`) } // End of list of possible types for union field `_retrieval_metadata`. // Union field `_google_maps_widget_context_token` can be only one of the // following: "googleMapsWidgetContextToken": string // End of list of possible types for union field // `_google_maps_widget_context_token`. } ``` |

| 欄位 ||
|---|---|
| `webSearchQueries[]` | `string` 選填。用於產生內容的網路搜尋查詢。僅當接地來源為 Google Search 時，才會填入此欄位。 |
| `imageSearchQueries[]` | `string` 選填。用來產生內容的圖片搜尋查詢。僅當接地來源是 Google Search 且已啟用 Image Search search_type 時，才會填入此欄位。 |
| `retrievalQueries[]` | `string` 選填。由檢索工具執行的查詢。僅當接地來源是檢索工具時，才會填入此欄位，例如 Agent Platform Search。 |
| `groundingChunks[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.GroundingChunk`)`` 從接地來源擷取的支援參考清單。當接地來源為 Google Search、Agent Platform Search 或 Google Maps 時，會填入此欄位。 |
| `groundingSupports[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.GroundingSupport`)`` 選填。接地支援的清單，用於將產生的內容連接到接地區塊。當接地來源為 Google Search 或 Agent Platform Search 時，會填入此欄位。 |
| `sourceFlaggingUris[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.SourceFlaggingUri`)`` 選填。僅供輸出。可用於將地點或評論標記為不當內容的 URI 清單。唯有當接地來源是 Google Maps 時，才會填入此欄位。 |
| Union field `_search_entry_point`. `_search_entry_point` 只能是下列其中之一： ||
| `searchEntryPoint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.SearchEntryPoint`)`` 選填。可用於顯示搜尋結果的網路搜尋進入點。僅當接地來源為 Google Search 時，才會填入此欄位。 |
| Union field `_retrieval_metadata`. `_retrieval_metadata` 只能是下列其中之一： ||
| `retrievalMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.RetrievalMetadata`)`` 選填。僅供輸出。與檢索接地來源相關的中繼資料。 |
| Union field `_google_maps_widget_context_token`. `_google_maps_widget_context_token` 只能是下列其中之一： ||
| `googleMapsWidgetContextToken` | `string` 選填。僅供輸出。可用於呈現帶有上下文資料的 Google Maps widget 的 token。僅當接地來源為 Google Maps 時，才會填入此欄位。 |

### SearchEntryPoint

| JSON 表示法 |
|---|
| ``` { "renderedContent": string, "sdkBlob": string } ``` |

| 欄位 ||
|---|---|
| `renderedContent` | `string` 選填。可內嵌於網頁或應用程式 webview 的 HTML 片段。此片段會顯示搜尋結果，包括 title、URL 及搜尋結果的簡短描述。 |
| `sdkBlob` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。一個 base64 編碼的 JSON 物件，包含搜尋查詢清單及其對應的搜尋 URL。此資訊可用來建置自訂搜尋 UI。base64 編碼字串。 |

### GroundingChunk

| JSON 表示法 |
|---|
| ``` { // Union field `chunk_type` can be only one of the following: "web": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Web`) }, "retrievedContext": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.RetrievedContext`) }, "maps": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Maps`) } // End of list of possible types for union field `chunk_type`. } ``` |

| 欄位 ||
|---|---|
| Union field `chunk_type`。接地區塊的來源，可來自 Google Search、Agent Platform Search 或 Google Maps。 `chunk_type` 只能是下列其中之一： ||
| `web` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Web`)`` 來自網頁的接地區塊，通常來自 Google Search。請參閱 `Web` 訊息，取得詳細資訊。 |
| `retrievedContext` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.RetrievedContext`)`` 由檢索工具（例如 Agent Platform Search）從資料來源擷取的接地區塊。請參閱 `RetrievedContext` 訊息以取得詳細資訊 |
| `maps` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Maps`)`` 來自 Google Maps 的接地區塊。請參閱 `Maps` 訊息，取得詳細資訊。 |

### Web

| JSON 表示法 |
|---|
| ``` { // Union field `_uri` can be only one of the following: "uri": string // End of list of possible types for union field `_uri`. // Union field `_title` can be only one of the following: "title": string // End of list of possible types for union field `_title`. // Union field `_domain` can be only one of the following: "domain": string // End of list of possible types for union field `_domain`. } ``` |

| 欄位 ||
|---|---|
| Union field `_uri`. `_uri` 只能是下列其中之一： ||
| `uri` | `string` 包含證據的網頁 URI。 |
| Union field `_title`. `_title` 只能是下列其中之一： ||
| `title` | `string` 包含證據的網頁標題。 |
| Union field `_domain`. `_domain` 只能是下列其中之一： ||
| `domain` | `string` 包含證據的網頁網域。這可用於篩除低品質來源。 |

### RetrievedContext

| JSON 表示法 |
|---|
| ``` { // Union field `context_details` can be only one of the following: "ragChunk": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.RagChunk`) } // End of list of possible types for union field `context_details`. // Union field `_uri` can be only one of the following: "uri": string // End of list of possible types for union field `_uri`. // Union field `_title` can be only one of the following: "title": string // End of list of possible types for union field `_title`. // Union field `_text` can be only one of the following: "text": string // End of list of possible types for union field `_text`. // Union field `_document_name` can be only one of the following: "documentName": string // End of list of possible types for union field `_document_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `context_details`。提供有關擷取之上下文的工具特定詳細資料。這可讓不同類型的擷取工具傳回其各自的特定中繼資料。 `context_details` 只能是下列其中之一： ||
| `ragChunk` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.RagChunk`)`` Retrieval-Augmented Generation (RAG) 檢索結果的額外上下文。僅在使用 RAG 檢索工具時填入。 |
| Union field `_uri`. `_uri` 只能是下列其中之一： ||
| `uri` | `string` 擷取之資料來源的 URI。 |
| Union field `_title`. `_title` 只能是下列其中之一： ||
| `title` | `string` 擷取之資料來源的標題。 |
| Union field `_text`. `_text` 只能是下列其中之一： ||
| `text` | `string` 擷取之資料來源的內容。 |
| Union field `_document_name`. `_document_name` 只能是下列其中之一： ||
| `documentName` | `string` 僅供輸出。所參照 Agent Platform Search 文件的完整資源名稱。這用於識別所擷取的特定文件。格式為 `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}`. |

### RagChunk

| JSON 表示法 |
|---|
| ``` { "text": string, "fileId": string, "chunkId": string, // Union field `_page_span` can be only one of the following: "pageSpan": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.PageSpan`) } // End of list of possible types for union field `_page_span`. } ``` |

| 欄位 ||
|---|---|
| `text` | `string` 區塊的內容。 |
| `fileId` | `string` 區塊所屬檔案的 ID。 |
| `chunkId` | `string` 區塊的 ID。 |
| Union field `_page_span`. `_page_span` 只能是下列其中之一： ||
| `pageSpan` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.PageSpan`)`` 若有值，代表區塊在文件中的開始與結束位置。 |

### PageSpan

| JSON 表示法 |
|---|
| ``` { "firstPage": integer, "lastPage": integer } ``` |

| 欄位 ||
|---|---|
| `firstPage` | `integer` 區塊在文件中開始的頁面。包含。以 1 為起始索引。 |
| `lastPage` | `integer` 區塊在文件中結束的頁面。包含。以 1 為起始索引。 |

### Maps

| JSON 表示法 |
|---|
| ``` { "placeAnswerSources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.PlaceAnswerSources`) }, // Union field `_uri` can be only one of the following: "uri": string // End of list of possible types for union field `_uri`. // Union field `_title` can be only one of the following: "title": string // End of list of possible types for union field `_title`. // Union field `_text` can be only one of the following: "text": string // End of list of possible types for union field `_text`. // Union field `_place_id` can be only one of the following: "placeId": string // End of list of possible types for union field `_place_id`. } ``` |

| 欄位 ||
|---|---|
| `placeAnswerSources` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.PlaceAnswerSources`)`` 用於產生地點答案的來源。這包括用於產生答案的評論摘要和相片，以及用於標記內容的 URI。 |
| Union field `_uri`. `_uri` 只能是下列其中之一： ||
| `uri` | `string` 地點的 URI。 |
| Union field `_title`. `_title` 只能是下列其中之一： ||
| `title` | `string` 地點的標題。 |
| Union field `_text`. `_text` 只能是下列其中之一： ||
| `text` | `string` 地點答案的文字。|
| Union field `_place_id`. `_place_id` 只能是下列其中之一： ||
| `placeId` | `string` 此 Place 的資源名稱，格式為 `places/{place_id}` 格式。這可用於在 Google Maps API 中查詢地點。 |

### PlaceAnswerSources

| JSON 表示法 |
|---|
| ``` { "reviewSnippets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ReviewSnippet`) } ] } ``` |

| 欄位 ||
|---|---|
| `reviewSnippets[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ReviewSnippet`)`` 用於產生答案的評論片段。 |

### ReviewSnippet

| JSON 表示法 |
|---|
| ``` { "reviewId": string, "googleMapsUri": string, "title": string } ``` |

| 欄位 ||
|---|---|
| `reviewId` | `string` 所引用評論的 ID。 |
| `googleMapsUri` | `string` 用於在 Google Maps 上顯示評論的連結。 |
| `title` | `string` 評論的標題。 |

### GroundingSupport

| JSON 表示法 |
|---|
| ``` { "groundingChunkIndices": [ integer ], "confidenceScores": [ number ], "renderedParts": [ integer ], // Union field `_segment` can be only one of the following: "segment": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Segment`) } // End of list of possible types for union field `_segment`. } ``` |

| 欄位 ||
|---|---|
| `groundingChunkIndices[]` | `integer` 指向……的索引清單 `grounding_chunks` 的欄位 `GroundingMetadata` 訊息。這些索引指定哪些接地區塊支援內容片段中提出的主張。例如，若此欄位具有下列值 `[1, 3]`，表示 `grounding_chunks[1]` 與 `grounding_chunks[3]` 是內容區段中該主張的來源。 |
| `confidenceScores[]` | `number` 支援參照的信心分數。此清單與……平行 `grounding_chunk_indices` list。分數是介於 0.0 與 1.0 之間的值；分數越高，表示參考資料支持該主張的信心越高。對於 Gemini 2.0 及更早版本，此清單的大小與 `grounding_chunk_indices`。對於 Gemini 2.5 及更新版本，此清單為空，且應忽略。 |
| `renderedParts[]` | `integer` 的索引 `rendered_parts` 的欄位 `GroundingMetadata` 訊息。這些索引指定哪些轉譯部分與此支援訊息相關聯。 |
| Union field `_segment`. `_segment` 只能是下列其中之一： ||
| `segment` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.Segment`)`` 此支援訊息所適用的內容區段。 |

### Segment

| JSON 表示法 |
|---|
| ``` { "partIndex": integer, "startIndex": integer, "endIndex": integer, "text": string } ``` |

| 欄位 ||
|---|---|
| `partIndex` | `integer` 僅供輸出。……的索引 `Part` 此區段所屬的物件。這有助於將區段與內容的特定部分建立關聯。 |
| `startIndex` | `integer` 僅供輸出。區段在……中的起始索引 `Part`，以位元組為單位。這標記區段的開頭且為包含式，表示此索引位置的位元組是區段的第一個位元組。 |
| `endIndex` | `integer` 僅供輸出。區段在……中的結束索引 `Part`，以位元組為單位。這標記區段的結尾，且為排除式，表示區段包含的內容最多到（但不含）此索引的位元組。 |
| `text` | `string` 僅供輸出。片段的文字。 |

### RetrievalMetadata

| JSON 表示法 |
|---|
| ``` { "googleSearchDynamicRetrievalScore": number } ``` |

| 欄位 ||
|---|---|
| `googleSearchDynamicRetrievalScore` | `number` 選填。一個分數，表示 Google Search 查詢有助於回答提示詞的可能性。分數範圍為 `[0, 1]`。分數為 1 表示模型確信搜尋會有幫助，0 表示模型不這麼認為。只有在啟用 Google Search 接地與動態擷取時，才會填入此分數。此分數用於判斷是否觸發搜尋。 |

### SourceFlaggingUri

| JSON 表示法 |
|---|
| ``` { "sourceId": string, "flagContentUri": string } ``` |

| 欄位 ||
|---|---|
| `sourceId` | `string` 地點或評論的 ID。 |
| `flagContentUri` | `string` 可用於標記內容的 URI。 |

### UrlContextMetadata

| JSON 表示法 |
|---|
| ``` { "urlMetadata": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.UrlMetadata`) } ] } ``` |

| 欄位 ||
|---|---|
| `urlMetadata[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.UrlMetadata`)`` 僅供輸出。URL 中繼資料的清單，工具所擷取的每個 URL 各有一筆項目。 |

### UrlMetadata

| JSON 表示法 |
|---|
| ``` { "retrievedUrl": string, "urlRetrievalStatus": enum (`UrlRetrievalStatus`) } ``` |

| 欄位 ||
|---|---|
| `retrievedUrl` | `string` 由工具擷取的 URL。|
| `urlRetrievalStatus` | ``enum (`UrlRetrievalStatus`)`` URL 擷取的狀態。|

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix epoch 1970-01-01T00:00:00Z 起的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含）（其對應於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的非負秒數小數部分。此欄位是持續時間的奈秒部分，並非 seconds 的替代表示。帶有小數的負秒數值，其 nanos 值仍必須為非負，並依時間向前計數。必須介於 0 與 999,999,999 之間（含）。 |

### PromptFeedback

| JSON 表示法 |
|---|
| ``` { "blockReason": enum (`BlockedReason`), "safetyRatings": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.SafetyRating`) } ], "blockReasonMessage": string } ``` |

| 欄位 ||
|---|---|
| `blockReason` | ``enum (`BlockedReason`)`` 僅供輸出。提示詞被封鎖的原因。 |
| `safetyRatings[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.SafetyRating`)`` 僅供輸出。提示詞的安全評分清單。每個類別各有一個評分。 |
| `blockReasonMessage` | `string` 僅供輸出。可讀訊息，說明提示詞遭到封鎖的原因。 |

### UsageMetadata

| JSON 表示法 |
|---|
| ``` { "promptTokenCount": integer, "candidatesTokenCount": integer, "totalTokenCount": integer, "toolUsePromptTokenCount": integer, "thoughtsTokenCount": integer, "cachedContentTokenCount": integer, "promptTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`) } ], "cacheTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`) } ], "candidatesTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`) } ], "toolUsePromptTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`) } ], "trafficType": enum (`TrafficType`) } ``` |

| 欄位 ||
|---|---|
| `promptTokenCount` | `integer` 提示詞中的 token 總數。這包括請求中提供的任何文字、圖片或其他媒體。當 `cached_content` 已設定時，這也會包含快取內容中的 token 數。 |
| `candidatesTokenCount` | `integer` 產生的候選項目中的 tokens 總數。 |
| `totalTokenCount` | `integer` 整個請求的 token 總數。這是總和： `prompt_token_count`, `candidates_token_count`, `tool_use_prompt_token_count`，和 `thoughts_token_count`. |
| `toolUsePromptTokenCount` | `integer` 僅供輸出。工具執行結果中的 tokens 數量；若適用，這些結果會作為輸入提供回模型。 |
| `thoughtsTokenCount` | `integer` 僅供輸出。模型產生之「thoughts」輸出中，屬於其中的 tokens 數量（若適用）。 |
| `cachedContentTokenCount` | `integer` 僅供輸出。此請求所用快取內容中的 token 數量。 |
| `promptTokensDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`)`` 僅供輸出。提示詞中各模態的 token 數量詳細明細。 |
| `cacheTokensDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`)`` 僅供輸出。快取內容中各個模態的 token 數量詳細分解。 |
| `candidatesTokensDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`)`` 僅供輸出。生成的候選項目中各個模態的 token 數量詳細分解。 |
| `toolUsePromptTokensDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`)`` 僅供輸出。依模態詳細細分工具執行結果中的 token 計數，這些結果會作為輸入提供回模型。 |
| `trafficType` | ``enum (`TrafficType`)`` 僅供輸出。此請求的流量類型。 |

### ModalityTokenCount

| JSON 表示法 |
|---|
| ``` { "modality": enum (`Modality`), "tokenCount": integer } ``` |

| 欄位 ||
|---|---|
| `modality` | ``enum (`Modality`)`` 此 token 計數所適用的模態。 |
| `tokenCount` | `integer` 此模態所計數的 token 數量。 |

### 工具註解

破壞性提示：❌ \| 冪等提示：✅ \| 唯讀提示：✅ \| 開放世界提示：✅