---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/augment_prompt"
lastmod: "2026-07-30T18:17:57+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# MCP 工具參考：aiplatform.googleapis.com Stay organized with collections Save and categorize content based on your preferences.



## Tool: `augment_prompt`

使用從 RAG Engine 語料庫擷取的接地上下文來擴增使用者提示詞，並傳回增強後的提示詞，適合 LLM 據此產生有根據且附引用的回應。當使用者希望下一個生成步驟以其 RAG 語料庫為依據，而不是手動擷取上下文並將其編入提示詞時，請使用此工具。

與 `retrieve_contexts` 不同：該工具傳回原始上下文；此工具傳回可直接傳送的擴增提示詞。格式：'projects/{project\_id}/locations/{region}'。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。

**參數** \* `parent`：父項資源，格式為 `projects/{project}/locations/{location}`。\* `contents`：要擴增的輸入提示詞內容，採用 `Content` 形式。僅支援文字。\* `vertex_rag_store`：要從中擷取接地上下文的 RAG store。\* `vertex_rag_store.rag_resources`：要使用的 RAG 資源清單。\* `vertex_rag_store.rag_resources.rag_corpus`：RAG 語料庫資源名稱。\* `model`：擴增提示詞將傳送至的下游模型選填中繼資料。\* `model.model`：模型識別碼（例如 `gemini-2.5-flash`）。\* `model.model_version`：模型版本（如果已知）。

下列範例示範如何使用 `curl` 呼叫 `augment_prompt` MCP 工具。

| Curl 請求 |
| --- |
| ``` curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{   "method": "tools/call",   "params": {     "name": "augment_prompt",     "arguments": {       // provide these details according to the tool's MCP specification     }   },   "jsonrpc": "2.0",   "id": 1 }' ``` |

## 輸入結構描述

AugmentPrompt 的請求訊息。

### AugmentPromptRequest

| JSON 表示法 |
| --- |
| ``` {   "parent": string,   "contents": [     {       object (Content)     }   ],   "model": {     object (Model)   },    // Union field data_source can be only one of the following:   "vertexRagStore": {     object (VertexRagStore)   }   // End of list of possible types for union field data_source. } ``` |

| 欄位 | |
| --- | --- |
| `parent` | `string`  必填。 要從中擴增提示詞的位置資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。 |
| `contents[]` | `object (Content)`  選填。 要擴增的輸入內容，目前僅支援文字格式。 |
| `model` | `object (Model)`  選填。 後端已部署模型的中繼資料。 |
| Union field `data_source`。 擷取上下文的資料來源。 `data_source` 只能是下列其中之一： | |
| `vertexRagStore` | `object (VertexRagStore)`  選填。 從 Vertex RagStore 擷取上下文。 |

### VertexRagStore

| JSON 表示法 |
| --- |
| ``` {   "ragResources": [     {       object (RagResource)     }   ],   "ragRetrievalConfig": {     object (RagRetrievalConfig)   },    // Union field _similarity_top_k can be only one of the following:   "similarityTopK": integer   // End of list of possible types for union field _similarity_top_k.    // Union field _vector_distance_threshold can be only one of the following:   "vectorDistanceThreshold": number   // End of list of possible types for union field _vector_distance_threshold. } ``` |

| 欄位 | |
| --- | --- |
| `ragResources[]` | `object (RagResource)`  選填。 RAG 來源的表示法。可用來僅指定語料庫或 RAG 檔案。目前僅支援一個語料庫，或來自同一個語料庫的多個檔案。日後可能會開放支援多個語料庫。 |
| `ragRetrievalConfig` | `object (RagRetrievalConfig)`  選填。 RAG 查詢的擷取設定。 |
| Union field `_similarity_top_k`。  `_similarity_top_k` 只能是下列其中之一： | |
| `similarityTopK (deprecated)` | `integer`  此項目已淘汰！  選填。 要從所選語料庫傳回的前 k 名結果數量。 |
| Union field `_vector_distance_threshold`。  `_vector_distance_threshold` 只能是下列其中之一： | |
| `vectorDistanceThreshold (deprecated)` | `number`  此項目已淘汰！  選填。 僅傳回向量距離小於門檻的結果。 |

### RagResource

| JSON 表示法 |
| --- |
| ``` {   "ragCorpus": string,   "ragFileIds": [     string   ] } ``` |

| 欄位 | |
| --- | --- |
| `ragCorpus` | `string`  選填。 RagCorpora 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `ragFileIds[]` | `string`  選填。 rag\_file\_id。檔案應位於 rag\_corpus 欄位中設定的同一個 rag\_corpus 內。 |

### RagRetrievalConfig

| JSON 表示法 |
| --- |
| ``` {   "topK": integer,   "filter": {     object (Filter)   },   "ranking": {     object (Ranking)   } } ``` |

| 欄位 | |
| --- | --- |
| `topK` | `integer`  選填。 要擷取的上下文數量。 |
| `filter` | `object (Filter)`  選填。 篩選器的設定。 |
| `ranking` | `object (Ranking)`  選填。 排名與重新排名的設定。 |

### Filter

| JSON 表示法 |
| --- |
| ``` {   "metadataFilter": string,    // Union field vector_db_threshold can be only one of the following:   "vectorDistanceThreshold": number,   "vectorSimilarityThreshold": number   // End of list of possible types for union field vector_db_threshold. } ``` |

| 欄位 | |
| --- | --- |
| `metadataFilter` | `string`  選填。 用於中繼資料篩選的字串。 |
| Union field `vector_db_threshold`。 根據向量距離或向量相似度，篩選從向量資料庫擷取的上下文。 `vector_db_threshold` 只能是下列其中之一： | |
| `vectorDistanceThreshold` | `number`  選填。 僅傳回向量距離小於門檻的上下文。 |
| `vectorSimilarityThreshold` | `number`  選填。 僅傳回向量相似度大於門檻的上下文。 |

### Ranking

| JSON 表示法 |
| --- |
| ``` {    // Union field ranking_config can be only one of the following:   "rankService": {     object (RankService)   },   "llmRanker": {     object (LlmRanker)   }   // End of list of possible types for union field ranking_config. } ``` |

| 欄位 | |
| --- | --- |
| Union field `ranking_config`。 排名的設定選項。目前僅支援 Rank Service。 `ranking_config` 只能是下列其中之一： | |
| `rankService` | `object (RankService)`  選填。 Rank Service 的設定。 |
| `llmRanker` | `object (LlmRanker)`  選填。 LlmRanker 的設定。 |

### RankService

| JSON 表示法 |
| --- |
| ``` {    // Union field _model_name can be only one of the following:   "modelName": string   // End of list of possible types for union field _model_name. } ``` |

| 欄位 | |
| --- | --- |
| Union field `_model_name`。  `_model_name` 只能是下列其中之一： | |
| `modelName` | `string`  選填。 排名服務的模型名稱。格式：`semantic-ranker-512@latest` |

### LlmRanker

| JSON 表示法 |
| --- |
| ``` {    // Union field _model_name can be only one of the following:   "modelName": string   // End of list of possible types for union field _model_name. } ``` |

| 欄位 | |
| --- | --- |
| Union field `_model_name`。  `_model_name` 只能是下列其中之一： | |
| `modelName` | `string`  選填。 用於排名的模型名稱。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models)。 |

### Content

| JSON 表示法 |
| --- |
| ``` {   "role": string,   "parts": [     {       object (Part)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `role` | `string`  選填。 內容的產生者。必須是 'user' 或 'model'。如果未設定，服務會預設為 'user'。 |
| `parts[]` | `object (Part)`  必填。 組成單一訊息的 `Part` 物件清單。訊息的各部分可以有不同的 MIME 類型。`Content` 訊息必須至少有一個 `Part`。 |

### Part

| JSON 表示法 |
| --- |
| ``` {   "thought": boolean,   "thoughtSignature": string,   "mediaResolution": {     object (MediaResolution)   },   "audioTranscription": {     object (AudioTranscription)   },    // Union field data can be only one of the following:   "text": string,   "inlineData": {     object (Blob)   },   "fileData": {     object (FileData)   },   "functionCall": {     object (FunctionCall)   },   "functionResponse": {     object (FunctionResponse)   },   "executableCode": {     object (ExecutableCode)   },   "codeExecutionResult": {     object (CodeExecutionResult)   }   // End of list of possible types for union field data.    // Union field metadata can be only one of the following:   "videoMetadata": {     object (VideoMetadata)   }   // End of list of possible types for union field metadata. } ``` |

| 欄位 | |
| --- | --- |
| `thought` | `boolean`  選填。 表示 `part` 是否代表模型的思考過程或推理。 |
| `thoughtSignature` | `string (bytes format)`  選填。 思考的不透明簽章，可在後續請求中重複使用。Base64 編碼的字串。 |
| `mediaResolution` | `object (MediaResolution)`  每個部分的媒體解析度。輸入媒體的媒體解析度。 |
| `audioTranscription` | `object (AudioTranscription)`  選填。 音訊（輸入或輸出）轉錄文字。只有在這個 Part 包含音訊資料時才會設定此欄位。 |
| Union field `data`。  `data` 只能是下列其中之一： | |
| `text` | `string`  選填。 部分的文字內容。透過 VSCode Gemini Code Assist 擴充功能傳送時，對 @提及項目的參照會轉換為 Markdown 粗體文字。例如 `@my-repo` 會由 IDE 代理程式轉換為 `**my-repo**` 後傳送。 |
| `inlineData` | `object (Blob)`  選填。 部分的內嵌資料內容。可用於在請求中加入圖片、音訊或影片。 |
| `fileData` | `object (FileData)`  選填。 部分的 URI 型資料。可用於加入 Google Cloud Storage 中的檔案。 |
| `functionCall` | `object (FunctionCall)`  選填。 模型傳回的預測函式呼叫。包含要呼叫的函式名稱，以及要傳遞給函式的引數。 |
| `functionResponse` | `object (FunctionResponse)`  選填。 函式呼叫的結果。用於向模型提供其預測之函式呼叫的結果。 |
| `executableCode` | `object (ExecutableCode)`  選填。 模型產生的程式碼，預計要加以執行。 |
| `codeExecutionResult` | `object (CodeExecutionResult)`  選填。 執行 `ExecutableCode` 的結果。 |
| Union field `metadata`。  `metadata` 只能是下列其中之一： | |
| `videoMetadata` | `object (VideoMetadata)`  選填。 影片中繼資料。只有在影片資料以 inline\_data 或 file\_data 形式提供時，才應指定中繼資料。 |

### Blob

| JSON 表示法 |
| --- |
| ``` {   "mimeType": string,   "data": string,   "displayName": string } ``` |

| 欄位 | |
| --- | --- |
| `mimeType` | `string`  必填。 來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (bytes format)`  必填。 資料的原始位元組。Base64 編碼的字串。 |
| `displayName` | `string`  選填。 Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅在提示詞管理的 `PromptMessage` 中傳回。僅在啟用伺服器端工具（`code_execution`、`google_search` 和 `url_context`）時，才會用於 Gemini 呼叫。 |

### FileData

| JSON 表示法 |
| --- |
| ``` {   "mimeType": string,   "fileUri": string,   "displayName": string } ``` |

| 欄位 | |
| --- | --- |
| `mimeType` | `string`  必填。 來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string`  必填。 檔案在 Google Cloud Storage 中的 URI。 |
| `displayName` | `string`  選填。 檔案的顯示名稱。用於提供標籤或檔名，以區分不同的檔案。此欄位僅在提示詞管理的 `PromptMessage` 中傳回。僅在啟用伺服器端工具（`code_execution`、`google_search` 和 `url_context`）時，才會用於 Gemini 呼叫。 |

### FunctionCall

| JSON 表示法 |
| --- |
| ``` {   "id": string,   "name": string,   "args": {     object   },   "partialArgs": [     {       object (PartialArg)     }   ],   "willContinue": boolean } ``` |

| 欄位 | |
| --- | --- |
| `id` | `string`  選填。 函式呼叫的專屬 ID。如果有填入，用戶端會執行 `function_call`，並傳回具有相符 `id` 的回應。 |
| `name` | `string`  選填。 要呼叫的函式名稱。與 `FunctionDeclaration.name` 相符。 |
| `args` | `object (Struct format)`  選填。 JSON 物件格式的函式參數與值。參數詳情請參閱 `FunctionDeclaration.parameters`。 |
| `partialArgs[]` | `object (PartialArg)`  選填。 函式呼叫的部分引數值。如果有提供，代表以增量方式串流傳輸的引數／欄位。 |
| `willContinue` | `boolean`  選填。 這是否為 FunctionCall 的最後一部分。如果為 true，預期後面還會有目前 FunctionCall 的另一則部分訊息。 |

### Struct

| JSON 表示法 |
| --- |
| ``` {   "fields": {     string: value,     ...   } } ``` |

| 欄位 | |
| --- | --- |
| `fields` | `map (key: string, value: value (Value format))`  動態類型值的無序對應表。  包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

### FieldsEntry

| JSON 表示法 |
| --- |
| ``` {   "key": string,   "value": value } ``` |

| 欄位 | |
| --- | --- |
| `key` | `string` |
| `value` | `value (Value format)` |

### Value

| JSON 表示法 |
| --- |
| ``` {    // Union field kind can be only one of the following:   "nullValue": null,   "numberValue": number,   "stringValue": string,   "boolValue": boolean,   "structValue": {     object   },   "listValue": array   // End of list of possible types for union field kind. } ``` |

| 欄位 | |
| --- | --- |
| Union field `kind`。 值的種類。 `kind` 只能是下列其中之一： | |
| `nullValue` | `null`  代表 JSON `null`。 |
| `numberValue` | `number`  代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。此類型也無法代表較大的 Int64 值，因為 JSON 格式通常不支援在其數字類型中使用這類值。 |
| `stringValue` | `string`  代表 JSON 字串。 |
| `boolValue` | `boolean`  代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | `object (Struct format)`  代表 JSON 物件。 |
| `listValue` | `array (ListValue format)`  代表 JSON 陣列。 |

### ListValue

| JSON 表示法 |
| --- |
| ``` {   "values": [     value   ] } ``` |

| 欄位 | |
| --- | --- |
| `values[]` | `value (Value format)`  動態類型值的重複欄位。 |

### PartialArg

| JSON 表示法 |
| --- |
| ``` {   "jsonPath": string,   "willContinue": boolean,    // Union field delta can be only one of the following:   "nullValue": null,   "numberValue": number,   "stringValue": string,   "boolValue": boolean   // End of list of possible types for union field delta. } ``` |

| 欄位 | |
| --- | --- |
| `jsonPath` | `string`  必填。 串流傳輸中引數的 JSON Path（RFC 9535）。<https://datatracker.ietf.org/doc/html/rfc9535>。例如 "$.foo.bar[0].data". |
| `willContinue` | `boolean`  選填。 這是否不是同一個 json\_path 的最後一部分。如果為 true，預期後面還會有目前 json\_path 的另一則 PartialArg 訊息。 |
| Union field `delta`。 串流傳輸中欄位值的差異量。 `delta` 只能是下列其中之一： | |
| `nullValue` | `null`  選填。 代表 null 值。 |
| `numberValue` | `number`  選填。 代表雙精度浮點數值。 |
| `stringValue` | `string`  選填。 代表字串值。 |
| `boolValue` | `boolean`  選填。 代表布林值。 |

### FunctionResponse

| JSON 表示法 |
| --- |
| ``` {   "id": string,   "name": string,   "response": {     object   },   "parts": [     {       object (FunctionResponsePart)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `id` | `string`  選填。 此回應所對應函式呼叫的 ID。由用戶端填入，以對應函式呼叫的 `id`。 |
| `name` | `string`  必填。 要呼叫的函式名稱。與 `FunctionDeclaration.name` 和 `FunctionCall.name` 相符。 |
| `response` | `object (Struct format)`  必填。 JSON 物件格式的函式回應。使用 "output" 索引鍵指定函式輸出，使用 "error" 索引鍵指定錯誤詳情（如果有的話）。如果 "output" 與 "error" 索引鍵未指定，整個 "response" 會視為函式輸出。 |
| `parts[]` | `object (FunctionResponsePart)`  選填。 構成函式回應的已排序 `Parts`。各部分可以有不同的 IANA MIME 類型。 |

### FunctionResponsePart

| JSON 表示法 |
| --- |
| ``` {    // Union field data can be only one of the following:   "inlineData": {     object (FunctionResponseBlob)   },   "fileData": {     object (FunctionResponseFileData)   }   // End of list of possible types for union field data. } ``` |

| 欄位 | |
| --- | --- |
| Union field `data`。 函式回應部分的資料。 `data` 只能是下列其中之一： | |
| `inlineData` | `object (FunctionResponseBlob)`  內嵌媒體位元組。 |
| `fileData` | `object (FunctionResponseFileData)`  URI 型資料。 |

### FunctionResponseBlob

| JSON 表示法 |
| --- |
| ``` {   "mimeType": string,   "data": string,   "displayName": string } ``` |

| 欄位 | |
| --- | --- |
| `mimeType` | `string`  必填。 來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (bytes format)`  必填。 原始位元組。Base64 編碼的字串。 |
| `displayName` | `string`  選填。 Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅在提示詞管理的 PromptMessage 中傳回。目前僅在啟用伺服器端工具（code\_execution、google\_search 和 url\_context）時，才會用於 Gemini GenerateContent 呼叫。 |

### FunctionResponseFileData

| JSON 表示法 |
| --- |
| ``` {   "mimeType": string,   "fileUri": string,   "displayName": string } ``` |

| 欄位 | |
| --- | --- |
| `mimeType` | `string`  必填。 來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string`  必填。 URI。 |
| `displayName` | `string`  選填。 檔案資料的顯示名稱。用於提供標籤或檔名，以區分不同的檔案資料。此欄位僅在提示詞管理的 PromptMessage 中傳回。目前僅在啟用伺服器端工具（code\_execution、google\_search 和 url\_context）時，才會用於 Gemini GenerateContent 呼叫。 |

### ExecutableCode

| JSON 表示法 |
| --- |
| ``` {   "language": enum (Language),   "code": string,    // Union field _id can be only one of the following:   "id": string   // End of list of possible types for union field _id. } ``` |

| 欄位 | |
| --- | --- |
| `language` | `enum (Language)`  必填。 `code` 的程式設計語言。 |
| `code` | `string`  必填。 要執行的程式碼。 |
| Union field `_id`。  `_id` 只能是下列其中之一： | |
| `id` | `string`  選填。 `ExecutableCode` 部分的專屬識別碼。伺服器會傳回具有相符 `id` 的 `CodeExecutionResult`。 |

### CodeExecutionResult

| JSON 表示法 |
| --- |
| ``` {   "outcome": enum (Outcome),   "output": string,    // Union field _id can be only one of the following:   "id": string   // End of list of possible types for union field _id. } ``` |

| 欄位 | |
| --- | --- |
| `outcome` | `enum (Outcome)`  必填。 程式碼執行的結果。 |
| `output` | `string`  選填。 程式碼執行成功時包含 stdout，否則包含 stderr 或其他說明。 |
| Union field `_id`。  `_id` 只能是下列其中之一： | |
| `id` | `string`  選填。 此結果所對應 `ExecutableCode` 部分的識別碼。只有在對應的 `ExecutableCode` 有 ID 時才會填入。 |

### VideoMetadata

| JSON 表示法 |
| --- |
| ``` {   "startOffset": string,   "endOffset": string,   "fps": number } ``` |

| 欄位 | |
| --- | --- |
| `startOffset` | `string (Duration format)`  選填。 影片的開始偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `endOffset` | `string (Duration format)`  選填。 影片的結束偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `fps` | `number`  選填。 傳送給模型的影片影格率。如果未指定，預設值為 1.0。有效範圍為 (0.0, 24.0]。 |

### Duration

| JSON 表示法 |
| --- |
| ``` {   "seconds": string,   "nanos": integer } ``` |

| 欄位 | |
| --- | --- |
| `seconds` | `string (int64 format)`  時間範圍的有號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含端點）。注意：這些界限是根據以下算式得出：60 秒/分 \* 60 分/時 \* 24 時/日 \* 365.25 日/年 \* 10000 年 |
| `nanos` | `integer`  時間範圍在奈秒解析度下的有號秒小數。不到一秒的持續時間以 `seconds` 欄位為 0，加上正數或負數的 `nanos` 欄位來表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含端點）。 |

### MediaResolution

| JSON 表示法 |
| --- |
| ``` {    // Union field value can be only one of the following:   "level": enum (Level)   // End of list of possible types for union field value. } ``` |

| 欄位 | |
| --- | --- |
| Union field `value`。  `value` 只能是下列其中之一： | |
| `level` | `enum (Level)`  用於指定媒體的 tokenization 品質。 |

### AudioTranscription

| JSON 表示法 |
| --- |
| ``` {   "text": string,   "speakerLabel": string,   "words": [     {       object (WordInfo)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `text` | `string`  必填。 此音訊片段的轉錄文字。 |
| `speakerLabel` | `string`  選填。 用於識別此音訊片段說話者的標籤（例如 "spk\_1", "spk\_2"）。設定語者分離時會出現。 |
| `words[]` | `object (WordInfo)`  選填。 詳細的逐字轉錄內容與時間資訊。設定 word\_timestamp 時會出現。 |

### WordInfo

| JSON 表示法 |
| --- |
| ``` {   "word": string,   "startOffset": string,   "endOffset": string } ``` |

| 欄位 | |
| --- | --- |
| `word` | `string`  必填。 該字的轉錄內容。 |
| `startOffset` | `string (Duration format)`  選填。 該字相對於音訊開始時間的時間開始偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `endOffset` | `string (Duration format)`  選填。 該字相對於音訊開始時間的時間結束偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |

### Model

| JSON 表示法 |
| --- |
| ``` {   "model": string,   "modelVersion": string } ``` |

| 欄位 | |
| --- | --- |
| `model` | `string`  選填。 使用者將傳送擴增提示詞以產生內容的模型。 |
| `modelVersion` | `string`  選填。 後端已部署模型的模型版本。 |

### NullValue

代表 JSON `null`。

`NullValue` 是一個哨兵值，使用只有一個值的列舉來代表 `Value` Union type的 null 值。

類型為 `NullValue` 的欄位若有 `0` 以外的任何值，都視為無效。大多數 ProtoJSON 序列化器會發出 `Value`，並將 `null_value` 設為 JSON `null`，無論整數值為何，因此往返後會得到 `0` 值。

| 列舉 | |
| --- | --- |
| `NULL_VALUE` | Null 值。 |

### Language

產生程式碼支援的程式設計語言。

| 列舉 | |
| --- | --- |
| `LANGUAGE_UNSPECIFIED` | 未指定語言。不應使用此值。 |
| `PYTHON` | Python >= 3.10，可使用 numpy 與 simpy。 |

### Outcome

程式碼執行可能結果的列舉。

| 列舉 | |
| --- | --- |
| `OUTCOME_UNSPECIFIED` | 未指定狀態。不應使用此值。 |
| `OUTCOME_OK` | 程式碼執行已順利完成。`output` 包含 stdout（如果有的話）。 |
| `OUTCOME_FAILED` | 程式碼執行失敗。`output` 包含 stderr 與 stdout（如果有的話）。 |
| `OUTCOME_DEADLINE_EXCEEDED` | 程式碼執行時間過長，已遭到取消。可能會有部分的 `output`，也可能沒有。 |

### Level

媒體解析度層級。

| 列舉 | |
| --- | --- |
| `MEDIA_RESOLUTION_UNSPECIFIED` | 尚未設定媒體解析度。 |
| `MEDIA_RESOLUTION_LOW` | 媒體解析度設為低。 |
| `MEDIA_RESOLUTION_MEDIUM` | 媒體解析度設為中。 |
| `MEDIA_RESOLUTION_HIGH` | 媒體解析度設為高。 |
| `MEDIA_RESOLUTION_ULTRA_HIGH` | 媒體解析度設為超高。僅適用於圖片。 |

## 輸出結構描述

AugmentPrompt 的回應訊息。

### AugmentPromptResponse

| JSON 表示法 |
| --- |
| ``` {   "augmentedPrompt": [     {       object (Content)     }   ],   "facts": [     {       object (Fact)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `augmentedPrompt[]` | `object (Content)`  擴增後的提示詞，目前僅支援文字格式。 |
| `facts[]` | `object (Fact)`  從 RAG 資料來源擷取的事實。 |

### Content

| JSON 表示法 |
| --- |
| ``` {   "role": string,   "parts": [     {       object (Part)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `role` | `string`  選填。 內容的產生者。必須是 'user' 或 'model'。如果未設定，服務會預設為 'user'。 |
| `parts[]` | `object (Part)`  必填。 組成單一訊息的 `Part` 物件清單。訊息的各部分可以有不同的 MIME 類型。`Content` 訊息必須至少有一個 `Part`。 |

### Part

| JSON 表示法 |
| --- |
| ``` {   "thought": boolean,   "thoughtSignature": string,   "mediaResolution": {     object (MediaResolution)   },   "audioTranscription": {     object (AudioTranscription)   },    // Union field data can be only one of the following:   "text": string,   "inlineData": {     object (Blob)   },   "fileData": {     object (FileData)   },   "functionCall": {     object (FunctionCall)   },   "functionResponse": {     object (FunctionResponse)   },   "executableCode": {     object (ExecutableCode)   },   "codeExecutionResult": {     object (CodeExecutionResult)   }   // End of list of possible types for union field data.    // Union field metadata can be only one of the following:   "videoMetadata": {     object (VideoMetadata)   }   // End of list of possible types for union field metadata. } ``` |

| 欄位 | |
| --- | --- |
| `thought` | `boolean`  選填。 表示 `part` 是否代表模型的思考過程或推理。 |
| `thoughtSignature` | `string (bytes format)`  選填。 思考的不透明簽章，可在後續請求中重複使用。Base64 編碼的字串。 |
| `mediaResolution` | `object (MediaResolution)`  每個部分的媒體解析度。輸入媒體的媒體解析度。 |
| `audioTranscription` | `object (AudioTranscription)`  選填。 音訊（輸入或輸出）轉錄文字。只有在這個 Part 包含音訊資料時才會設定此欄位。 |
| Union field `data`。  `data` 只能是下列其中之一： | |
| `text` | `string`  選填。 部分的文字內容。透過 VSCode Gemini Code Assist 擴充功能傳送時，對 @提及項目的參照會轉換為 Markdown 粗體文字。例如 `@my-repo` 會由 IDE 代理程式轉換為 `**my-repo**` 後傳送。 |
| `inlineData` | `object (Blob)`  選填。 部分的內嵌資料內容。可用於在請求中加入圖片、音訊或影片。 |
| `fileData` | `object (FileData)`  選填。 部分的 URI 型資料。可用於加入 Google Cloud Storage 中的檔案。 |
| `functionCall` | `object (FunctionCall)`  選填。 模型傳回的預測函式呼叫。包含要呼叫的函式名稱，以及要傳遞給函式的引數。 |
| `functionResponse` | `object (FunctionResponse)`  選填。 函式呼叫的結果。用於向模型提供其預測之函式呼叫的結果。 |
| `executableCode` | `object (ExecutableCode)`  選填。 模型產生的程式碼，預計要加以執行。 |
| `codeExecutionResult` | `object (CodeExecutionResult)`  選填。 執行 `ExecutableCode` 的結果。 |
| Union field `metadata`。  `metadata` 只能是下列其中之一： | |
| `videoMetadata` | `object (VideoMetadata)`  選填。 影片中繼資料。只有在影片資料以 inline\_data 或 file\_data 形式提供時，才應指定中繼資料。 |

### Blob

| JSON 表示法 |
| --- |
| ``` {   "mimeType": string,   "data": string,   "displayName": string } ``` |

| 欄位 | |
| --- | --- |
| `mimeType` | `string`  必填。 來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (bytes format)`  必填。 資料的原始位元組。Base64 編碼的字串。 |
| `displayName` | `string`  選填。 Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅在提示詞管理的 `PromptMessage` 中傳回。僅在啟用伺服器端工具（`code_execution`、`google_search` 和 `url_context`）時，才會用於 Gemini 呼叫。 |

### FileData

| JSON 表示法 |
| --- |
| ``` {   "mimeType": string,   "fileUri": string,   "displayName": string } ``` |

| 欄位 | |
| --- | --- |
| `mimeType` | `string`  必填。 來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string`  必填。 檔案在 Google Cloud Storage 中的 URI。 |
| `displayName` | `string`  選填。 檔案的顯示名稱。用於提供標籤或檔名，以區分不同的檔案。此欄位僅在提示詞管理的 `PromptMessage` 中傳回。僅在啟用伺服器端工具（`code_execution`、`google_search` 和 `url_context`）時，才會用於 Gemini 呼叫。 |

### FunctionCall

| JSON 表示法 |
| --- |
| ``` {   "id": string,   "name": string,   "args": {     object   },   "partialArgs": [     {       object (PartialArg)     }   ],   "willContinue": boolean } ``` |

| 欄位 | |
| --- | --- |
| `id` | `string`  選填。 函式呼叫的專屬 ID。如果有填入，用戶端會執行 `function_call`，並傳回具有相符 `id` 的回應。 |
| `name` | `string`  選填。 要呼叫的函式名稱。與 `FunctionDeclaration.name` 相符。 |
| `args` | `object (Struct format)`  選填。 JSON 物件格式的函式參數與值。參數詳情請參閱 `FunctionDeclaration.parameters`。 |
| `partialArgs[]` | `object (PartialArg)`  選填。 函式呼叫的部分引數值。如果有提供，代表以增量方式串流傳輸的引數／欄位。 |
| `willContinue` | `boolean`  選填。 這是否為 FunctionCall 的最後一部分。如果為 true，預期後面還會有目前 FunctionCall 的另一則部分訊息。 |

### Struct

| JSON 表示法 |
| --- |
| ``` {   "fields": {     string: value,     ...   } } ``` |

| 欄位 | |
| --- | --- |
| `fields` | `map (key: string, value: value (Value format))`  動態類型值的無序對應表。  包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

### FieldsEntry

| JSON 表示法 |
| --- |
| ``` {   "key": string,   "value": value } ``` |

| 欄位 | |
| --- | --- |
| `key` | `string` |
| `value` | `value (Value format)` |

### Value

| JSON 表示法 |
| --- |
| ``` {    // Union field kind can be only one of the following:   "nullValue": null,   "numberValue": number,   "stringValue": string,   "boolValue": boolean,   "structValue": {     object   },   "listValue": array   // End of list of possible types for union field kind. } ``` |

| 欄位 | |
| --- | --- |
| Union field `kind`。 值的種類。 `kind` 只能是下列其中之一： | |
| `nullValue` | `null`  代表 JSON `null`。 |
| `numberValue` | `number`  代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。此類型也無法代表較大的 Int64 值，因為 JSON 格式通常不支援在其數字類型中使用這類值。 |
| `stringValue` | `string`  代表 JSON 字串。 |
| `boolValue` | `boolean`  代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | `object (Struct format)`  代表 JSON 物件。 |
| `listValue` | `array (ListValue format)`  代表 JSON 陣列。 |

### ListValue

| JSON 表示法 |
| --- |
| ``` {   "values": [     value   ] } ``` |

| 欄位 | |
| --- | --- |
| `values[]` | `value (Value format)`  動態類型值的重複欄位。 |

### PartialArg

| JSON 表示法 |
| --- |
| ``` {   "jsonPath": string,   "willContinue": boolean,    // Union field delta can be only one of the following:   "nullValue": null,   "numberValue": number,   "stringValue": string,   "boolValue": boolean   // End of list of possible types for union field delta. } ``` |

| 欄位 | |
| --- | --- |
| `jsonPath` | `string`  必填。 串流傳輸中引數的 JSON Path（RFC 9535）。<https://datatracker.ietf.org/doc/html/rfc9535>。例如 "$.foo.bar[0].data". |
| `willContinue` | `boolean`  選填。 這是否不是同一個 json\_path 的最後一部分。如果為 true，預期後面還會有目前 json\_path 的另一則 PartialArg 訊息。 |
| Union field `delta`。 串流傳輸中欄位值的差異量。 `delta` 只能是下列其中之一： | |
| `nullValue` | `null`  選填。 代表 null 值。 |
| `numberValue` | `number`  選填。 代表雙精度浮點數值。 |
| `stringValue` | `string`  選填。 代表字串值。 |
| `boolValue` | `boolean`  選填。 代表布林值。 |

### FunctionResponse

| JSON 表示法 |
| --- |
| ``` {   "id": string,   "name": string,   "response": {     object   },   "parts": [     {       object (FunctionResponsePart)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `id` | `string`  選填。 此回應所對應函式呼叫的 ID。由用戶端填入，以對應函式呼叫的 `id`。 |
| `name` | `string`  必填。 要呼叫的函式名稱。與 `FunctionDeclaration.name` 和 `FunctionCall.name` 相符。 |
| `response` | `object (Struct format)`  必填。 JSON 物件格式的函式回應。使用 "output" 索引鍵指定函式輸出，使用 "error" 索引鍵指定錯誤詳情（如果有的話）。如果 "output" 與 "error" 索引鍵未指定，整個 "response" 會視為函式輸出。 |
| `parts[]` | `object (FunctionResponsePart)`  選填。 構成函式回應的已排序 `Parts`。各部分可以有不同的 IANA MIME 類型。 |

### FunctionResponsePart

| JSON 表示法 |
| --- |
| ``` {    // Union field data can be only one of the following:   "inlineData": {     object (FunctionResponseBlob)   },   "fileData": {     object (FunctionResponseFileData)   }   // End of list of possible types for union field data. } ``` |

| 欄位 | |
| --- | --- |
| Union field `data`。 函式回應部分的資料。 `data` 只能是下列其中之一： | |
| `inlineData` | `object (FunctionResponseBlob)`  內嵌媒體位元組。 |
| `fileData` | `object (FunctionResponseFileData)`  URI 型資料。 |

### FunctionResponseBlob

| JSON 表示法 |
| --- |
| ``` {   "mimeType": string,   "data": string,   "displayName": string } ``` |

| 欄位 | |
| --- | --- |
| `mimeType` | `string`  必填。 來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (bytes format)`  必填。 原始位元組。Base64 編碼的字串。 |
| `displayName` | `string`  選填。 Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅在提示詞管理的 PromptMessage 中傳回。目前僅在啟用伺服器端工具（code\_execution、google\_search 和 url\_context）時，才會用於 Gemini GenerateContent 呼叫。 |

### FunctionResponseFileData

| JSON 表示法 |
| --- |
| ``` {   "mimeType": string,   "fileUri": string,   "displayName": string } ``` |

| 欄位 | |
| --- | --- |
| `mimeType` | `string`  必填。 來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string`  必填。 URI。 |
| `displayName` | `string`  選填。 檔案資料的顯示名稱。用於提供標籤或檔名，以區分不同的檔案資料。此欄位僅在提示詞管理的 PromptMessage 中傳回。目前僅在啟用伺服器端工具（code\_execution、google\_search 和 url\_context）時，才會用於 Gemini GenerateContent 呼叫。 |

### ExecutableCode

| JSON 表示法 |
| --- |
| ``` {   "language": enum (Language),   "code": string,    // Union field _id can be only one of the following:   "id": string   // End of list of possible types for union field _id. } ``` |

| 欄位 | |
| --- | --- |
| `language` | `enum (Language)`  必填。 `code` 的程式設計語言。 |
| `code` | `string`  必填。 要執行的程式碼。 |
| Union field `_id`。  `_id` 只能是下列其中之一： | |
| `id` | `string`  選填。 `ExecutableCode` 部分的專屬識別碼。伺服器會傳回具有相符 `id` 的 `CodeExecutionResult`。 |

### CodeExecutionResult

| JSON 表示法 |
| --- |
| ``` {   "outcome": enum (Outcome),   "output": string,    // Union field _id can be only one of the following:   "id": string   // End of list of possible types for union field _id. } ``` |

| 欄位 | |
| --- | --- |
| `outcome` | `enum (Outcome)`  必填。 程式碼執行的結果。 |
| `output` | `string`  選填。 程式碼執行成功時包含 stdout，否則包含 stderr 或其他說明。 |
| Union field `_id`。  `_id` 只能是下列其中之一： | |
| `id` | `string`  選填。 此結果所對應 `ExecutableCode` 部分的識別碼。只有在對應的 `ExecutableCode` 有 ID 時才會填入。 |

### VideoMetadata

| JSON 表示法 |
| --- |
| ``` {   "startOffset": string,   "endOffset": string,   "fps": number } ``` |

| 欄位 | |
| --- | --- |
| `startOffset` | `string (Duration format)`  選填。 影片的開始偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `endOffset` | `string (Duration format)`  選填。 影片的結束偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `fps` | `number`  選填。 傳送給模型的影片影格率。如果未指定，預設值為 1.0。有效範圍為 (0.0, 24.0]。 |

### Duration

| JSON 表示法 |
| --- |
| ``` {   "seconds": string,   "nanos": integer } ``` |

| 欄位 | |
| --- | --- |
| `seconds` | `string (int64 format)`  時間範圍的有號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含端點）。注意：這些界限是根據以下算式得出：60 秒/分 \* 60 分/時 \* 24 時/日 \* 365.25 日/年 \* 10000 年 |
| `nanos` | `integer`  時間範圍在奈秒解析度下的有號秒小數。不到一秒的持續時間以 `seconds` 欄位為 0，加上正數或負數的 `nanos` 欄位來表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含端點）。 |

### MediaResolution

| JSON 表示法 |
| --- |
| ``` {    // Union field value can be only one of the following:   "level": enum (Level)   // End of list of possible types for union field value. } ``` |

| 欄位 | |
| --- | --- |
| Union field `value`。  `value` 只能是下列其中之一： | |
| `level` | `enum (Level)`  用於指定媒體的 tokenization 品質。 |

### AudioTranscription

| JSON 表示法 |
| --- |
| ``` {   "text": string,   "speakerLabel": string,   "words": [     {       object (WordInfo)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `text` | `string`  必填。 此音訊片段的轉錄文字。 |
| `speakerLabel` | `string`  選填。 用於識別此音訊片段說話者的標籤（例如 "spk\_1", "spk\_2"）。設定語者分離時會出現。 |
| `words[]` | `object (WordInfo)`  選填。 詳細的逐字轉錄內容與時間資訊。設定 word\_timestamp 時會出現。 |

### WordInfo

| JSON 表示法 |
| --- |
| ``` {   "word": string,   "startOffset": string,   "endOffset": string } ``` |

| 欄位 | |
| --- | --- |
| `word` | `string`  必填。 該字的轉錄內容。 |
| `startOffset` | `string (Duration format)`  選填。 該字相對於音訊開始時間的時間開始偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `endOffset` | `string (Duration format)`  選填。 該字相對於音訊開始時間的時間結束偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |

### Fact

| JSON 表示法 |
| --- |
| ``` {    // Union field _query can be only one of the following:   "query": string   // End of list of possible types for union field _query.    // Union field _title can be only one of the following:   "title": string   // End of list of possible types for union field _title.    // Union field _uri can be only one of the following:   "uri": string   // End of list of possible types for union field _uri.    // Union field _summary can be only one of the following:   "summary": string   // End of list of possible types for union field _summary.    // Union field _vector_distance can be only one of the following:   "vectorDistance": number   // End of list of possible types for union field _vector_distance.    // Union field _score can be only one of the following:   "score": number   // End of list of possible types for union field _score.    // Union field _chunk can be only one of the following:   "chunk": {     object (RagChunk)   }   // End of list of possible types for union field _chunk. } ``` |

| 欄位 | |
| --- | --- |
| Union field `_query`。  `_query` 只能是下列其中之一： | |
| `query` | `string`  用於擷取此事實的查詢。 |
| Union field `_title`。  `_title` 只能是下列其中之一： | |
| `title` | `string`  如果有提供，指的是此事實的標題。 |
| Union field `_uri`。  `_uri` 只能是下列其中之一： | |
| `uri` | `string`  如果有提供，此 URI 會連結至事實的來源。 |
| Union field `_summary`。  `_summary` 只能是下列其中之一： | |
| `summary` | `string`  如果有提供，指的是事實的摘要／片段。 |
| Union field `_vector_distance`。  `_vector_distance` 只能是下列其中之一： | |
| `vectorDistance (deprecated)` | `number`  此項目已淘汰！  如果有提供，指的是查詢向量與此事實向量之間的距離。 |
| Union field `_score`。  `_score` 只能是下列其中之一： | |
| `score` | `number`  如果有提供，根據底層向量資料庫與所選的度量類型，分數可以是查詢與事實之間的距離或相似度，其範圍取決於度量類型。例如，如果度量類型為 COSINE\_DISTANCE，分數代表查詢與事實之間的距離。距離越大，事實與查詢的相關性越低。範圍為 [0, 2]，0 表示最相關，2 表示最不相關。 |
| Union field `_chunk`。  `_chunk` 只能是下列其中之一： | |
| `chunk` | `object (RagChunk)`  如果有提供，指的是區塊屬性。 |

### RagChunk

| JSON 表示法 |
| --- |
| ``` {   "text": string,    // Union field _page_span can be only one of the following:   "pageSpan": {     object (PageSpan)   }   // End of list of possible types for union field _page_span. } ``` |

| 欄位 | |
| --- | --- |
| `text` | `string`  區塊的內容。 |
| Union field `_page_span`。  `_page_span` 只能是下列其中之一： | |
| `pageSpan` | `object (PageSpan)`  如果有填入，代表區塊在文件中的開始與結束位置。 |

### PageSpan

| JSON 表示法 |
| --- |
| ``` {   "firstPage": integer,   "lastPage": integer } ``` |

| 欄位 | |
| --- | --- |
| `firstPage` | `integer`  區塊在文件中開始的頁面。包含該頁。從 1 開始編號。 |
| `lastPage` | `integer`  區塊在文件中結束的頁面。包含該頁。從 1 開始編號。 |

### NullValue

代表 JSON `null`。

`NullValue` 是一個哨兵值，使用只有一個值的列舉來代表 `Value` Union type的 null 值。

類型為 `NullValue` 的欄位若有 `0` 以外的任何值，都視為無效。大多數 ProtoJSON 序列化器會發出 `Value`，並將 `null_value` 設為 JSON `null`，無論整數值為何，因此往返後會得到 `0` 值。

| 列舉 | |
| --- | --- |
| `NULL_VALUE` | Null 值。 |

### Language

產生程式碼支援的程式設計語言。

| 列舉 | |
| --- | --- |
| `LANGUAGE_UNSPECIFIED` | 未指定語言。不應使用此值。 |
| `PYTHON` | Python >= 3.10，可使用 numpy 與 simpy。 |

### Outcome

程式碼執行可能結果的列舉。

| 列舉 | |
| --- | --- |
| `OUTCOME_UNSPECIFIED` | 未指定狀態。不應使用此值。 |
| `OUTCOME_OK` | 程式碼執行已順利完成。`output` 包含 stdout（如果有的話）。 |
| `OUTCOME_FAILED` | 程式碼執行失敗。`output` 包含 stderr 與 stdout（如果有的話）。 |
| `OUTCOME_DEADLINE_EXCEEDED` | 程式碼執行時間過長，已遭到取消。可能會有部分的 `output`，也可能沒有。 |

### Level

媒體解析度層級。

| 列舉 | |
| --- | --- |
| `MEDIA_RESOLUTION_UNSPECIFIED` | 尚未設定媒體解析度。 |
| `MEDIA_RESOLUTION_LOW` | 媒體解析度設為低。 |
| `MEDIA_RESOLUTION_MEDIUM` | 媒體解析度設為中。 |
| `MEDIA_RESOLUTION_HIGH` | 媒體解析度設為高。 |
| `MEDIA_RESOLUTION_ULTRA_HIGH` | 媒體解析度設為超高。僅適用於圖片。 |

### 工具註解

破壞性提示：❌ | 冪等性提示：✅ | 唯讀提示：✅ | 開放世界提示：❌




提供意見回饋
