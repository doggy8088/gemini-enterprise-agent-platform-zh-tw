---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/embed_content"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `embed_content`

將文字或多模態輸入轉換為高維向量表示（embedding），這對於語意搜尋、叢集和檢索增強生成（RAG）等任務至關重要。

下列範例示範如何使用 `curl` 呼叫 `embed_content` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "embed_content", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`PredictionService.EmbedContent` 的請求訊息。

### EmbedContentRequest

| JSON 表示法 |
|---|
| ``` { // Union field `_model` can be only one of the following: "model": string // End of list of possible types for union field `_model`. // Union field `_content` can be only one of the following: "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`) } // End of list of possible types for union field `_content`. // Union field `_title` can be only one of the following: "title": string // End of list of possible types for union field `_title`. // Union field `_task_type` can be only one of the following: "taskType": enum (`EmbeddingTaskType`) // End of list of possible types for union field `_task_type`. // Union field `_output_dimensionality` can be only one of the following: "outputDimensionality": integer // End of list of possible types for union field `_output_dimensionality`. // Union field `_auto_truncate` can be only one of the following: "autoTruncate": boolean // End of list of possible types for union field `_auto_truncate`. // Union field `_embed_content_config` can be only one of the following: "embedContentConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/embed_content#Input.Schema.EmbedContentConfig`) } // End of list of possible types for union field `_embed_content_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model`。  `_model` 只能是下列其中一項：||
| `model` | `string` 必填。 要求用來提供預測的發布者模型名稱。格式：`projects/{project}/locations/{location}/publishers/*/models/*` |
| Union field `_content`。  `_content` 只能是下列其中一項：||
| `content` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`)`` 必填。 要內嵌的內容。 |
| Union field `_title`。  `_title` 只能是下列其中一項：||
| `title (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 選填。已淘汰：請改用 EmbedContentConfig.title。文字的標題。 |
| Union field `_task_type`。  `_task_type` 只能是下列其中一項：||
| `taskType (deprecated)` | ``enum (`EmbeddingTaskType`)`` > [!WARNING] > 此項目已淘汰！ 選填。已淘汰：請改用 EmbedContentConfig.task_type。內嵌的任務類型。 |
| Union field `_output_dimensionality`。  `_output_dimensionality` 只能是下列其中一項：||
| `outputDimensionality (deprecated)` | `integer` > [!WARNING] > 此項目已淘汰！ 選填。已淘汰：請改用 EmbedContentConfig.output_dimensionality。輸出內嵌的縮減維度。如果設定，輸出內嵌中過多的值會從末尾截斷。 |
| Union field `_auto_truncate`。  `_auto_truncate` 只能是下列其中一項：||
| `autoTruncate (deprecated)` | `boolean` > [!WARNING] > 此項目已淘汰！ 選填。已淘汰：請改用 EmbedContentConfig.auto_truncate。是否在輸入內容超過最大序列長度時靜默截斷。 |
| Union field `_embed_content_config`。  `_embed_content_config` 只能是下列其中一項：||
| `embedContentConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/embed_content#Input.Schema.EmbedContentConfig`)`` 選填。 EmbedContent 請求的設定。 |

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
| Union field `data`。  `data` 只能是下列其中一項：||
| `text` | `string` 選填。 此部分的文字內容。從 VSCode Gemini Code Assist 擴充功能傳送時，對 @提及項目的參照會轉換為 Markdown 粗體文字。例如 `@my-repo` 會轉換為並傳送為 `**my-repo**`，由 IDE 代理傳送。 |
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Blob`)`` 選填。此部分的內嵌資料內容。可用來在請求中加入圖片、音訊或影片。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FileData`)`` 選填。此部分的 URI 式資料。可用來加入來自 Google Cloud Storage 的檔案。 |
| `functionCall` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionCall`)`` 選填。模型傳回的預測函式呼叫。其中包含要呼叫的函式名稱，以及要傳遞給該函式的引數。 |
| `functionResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponse`)`` 選填。函式呼叫的結果。用於向模型提供其預測之函式呼叫的結果。 |
| `executableCode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExecutableCode`)`` 選填。模型產生的程式碼，預計會被執行。 |
| `codeExecutionResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CodeExecutionResult`)`` 選填。執行 `ExecutableCode` 的結果。 |
| Union field `metadata`。  `metadata` 只能是下列其中一項：||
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
| `willContinue` | `boolean` 選填。是否為 FunctionCall 的最後一部分。如果為 true，預期接著會有另一個針對目前 FunctionCall 的部分訊息。 |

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

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中一項： ||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。此外也無法表示較大的 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態類型值的重複欄位。 |

### PartialArg

| JSON 表示法 |
|---|
| ``` { "jsonPath": string, "willContinue": boolean, // Union field `delta` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean // End of list of possible types for union field `delta`. } ``` |

| 欄位 ||
|---|---|
| `jsonPath` | `string` 必填。要串流之引數的 JSON Path (RFC 9535)。<https://datatracker.ietf.org/doc/html/rfc9535>。例如："$.foo.bar\[0\].data"。 |
| `willContinue` | `boolean` 選填。是否不是相同 json_path 的最後一部分。如果為 true，預期接著會有另一個針對目前 json_path 的 PartialArg 訊息。 |
| Union field `delta`。 串流傳輸中欄位值的差異量。 `delta` 只能是下列其中一項：||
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
| Union field `data`。 函式回應部分的資料。 `data` 只能是下列其中一項：||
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
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)`  時間範圍的有號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含端點）。注意：這些界限是根據以下算式得出：60 秒/分 \* 60 分/時 \* 24 時/日 \* 365.25 日/年 \* 10000 年 |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### MediaResolution

| JSON 表示法 |
|---|
| ``` { // Union field `value` can be only one of the following: "level": enum (`Level`) // End of list of possible types for union field `value`. } ``` |

| 欄位 ||
|---|---|
| Union field `value`。  `value` 只能是下列其中一項：||
| `level` | ``enum (`Level`)`` 指定媒體所用的 tokenization 品質。 |

### EmbedContentConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_title` can be only one of the following: "title": string // End of list of possible types for union field `_title`. // Union field `_task_type` can be only one of the following: "taskType": enum (`EmbeddingTaskType`) // End of list of possible types for union field `_task_type`. // Union field `_auto_truncate` can be only one of the following: "autoTruncate": boolean // End of list of possible types for union field `_auto_truncate`. // Union field `_output_dimensionality` can be only one of the following: "outputDimensionality": integer // End of list of possible types for union field `_output_dimensionality`. // Union field `_document_ocr` can be only one of the following: "documentOcr": boolean // End of list of possible types for union field `_document_ocr`. // Union field `_audio_track_extraction` can be only one of the following: "audioTrackExtraction": boolean // End of list of possible types for union field `_audio_track_extraction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_title`。  `_title` 只能是下列其中一項：||
| `title` | `string` 選填。 文字的標題。 僅適用於純文字內嵌模型。 |
| Union field `_task_type`。  `_task_type` 只能是下列其中一項：||
| `taskType` | ``enum (`EmbeddingTaskType`)`` 選填。 內嵌的任務類型。 僅適用於純文字內嵌模型。 |
| Union field `_auto_truncate`。  `_auto_truncate` 只能是下列其中一項：||
| `autoTruncate` | `boolean` 選填。 是否在輸入內容超過最大序列長度時靜默截斷。 僅適用於純文字內嵌模型。 |
| Union field `_output_dimensionality`。  `_output_dimensionality` 只能是下列其中一項：||
| `outputDimensionality` | `integer` 選填。 輸出內嵌的縮減維度。如果設定，輸出內嵌中過多的值會從末尾截斷。 |
| Union field `_document_ocr`。  `_document_ocr` 只能是下列其中一項：||
| `documentOcr` | `boolean` 選填。 是否對文件內容啟用 OCR。 |
| Union field `_audio_track_extraction`。  `_audio_track_extraction` 只能是下列其中一項：||
| `audioTrackExtraction` | `boolean` 選填。 是否從影片內容擷取音訊。 |

## 輸出結構描述

`PredictionService.EmbedContent` 的回應訊息。

### EmbedContentResponse

| JSON 表示法 |
|---|
| ``` { "embedding": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/embed_content#Output.Schema.Embedding`) }, "usageMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/embed_content#Output.Schema.UsageMetadata`) }, "truncated": boolean } ``` |

| 欄位 ||
|---|---|
| `embedding` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/embed_content#Output.Schema.Embedding`)`` 從輸入內容產生的內嵌。 |
| `usageMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/embed_content#Output.Schema.UsageMetadata`)`` 關於回應的用量中繼資料。 |
| `truncated` | `boolean` 輸入內容是否在產生內嵌之前遭到截斷。 |

### Embedding

| JSON 表示法 |
|---|
| ``` { "values": [ number ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | `number` 內嵌向量值。 |

### UsageMetadata

| JSON 表示法 |
|---|
| ``` { "promptTokenCount": integer, "candidatesTokenCount": integer, "totalTokenCount": integer, "toolUsePromptTokenCount": integer, "thoughtsTokenCount": integer, "cachedContentTokenCount": integer, "promptTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`) } ], "cacheTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`) } ], "candidatesTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`) } ], "toolUsePromptTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`) } ], "trafficType": enum (`TrafficType`) } ``` |

| 欄位 ||
|---|---|
| `promptTokenCount` | `integer` 提示詞中的 token 總數。這包括請求中提供的任何文字、圖片或其他媒體。當 `cached_content` 設定時，也包括快取內容中的 token 數量。 |
| `candidatesTokenCount` | `integer` 產生候選回應的 token 總數。 |
| `totalTokenCount` | `integer` 整個請求的 token 總數。這是 `prompt_token_count`、`candidates_token_count`、`tool_use_prompt_token_count` 和 `thoughts_token_count` 的總和。 |
| `toolUsePromptTokenCount` | `integer` 僅供輸出。 工具執行結果中的 token 數量，這些結果會做為輸入提供回模型（如果適用）。 |
| `thoughtsTokenCount` | `integer` 僅供輸出。 模型產生的 "thoughts" 輸出中所包含的 token 數量（如果適用）。 |
| `cachedContentTokenCount` | `integer` 僅供輸出。 此請求所用快取內容中的 token 數量。 |
| `promptTokensDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`)`` 僅供輸出。 提示詞中每個模態的 token 計數詳細明細。 |
| `cacheTokensDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`)`` 僅供輸出。 快取內容中每個模態的 token 計數詳細明細。 |
| `candidatesTokensDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`)`` 僅供輸出。 產生候選回應中每個模態的 token 計數詳細明細。 |
| `toolUsePromptTokensDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content#Output.Schema.ModalityTokenCount`)`` 僅供輸出。 工具執行結果的 token 計數按模態區分的詳細明細，這些結果會做為輸入提供回模型。 |
| `trafficType` | ``enum (`TrafficType`)`` 僅供輸出。 此請求的流量類型。 |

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