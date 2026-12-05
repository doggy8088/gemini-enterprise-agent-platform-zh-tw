---
title: "Content"
original_title: "Content"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content"
lastmod: "2026-12-02T17:02:43+00:00"
---

訊息的結構化資料內容。

`Content` 訊息包含 `role` 欄位（指出內容的產生者）與 `parts` 欄位（包含訊息的多部分資料）。
欄位 `role` `string` 選填。內容的產生者。必須是 'user' 或 'model'。

若未設定，服務會預設為 'user'。
`parts[]` ``object (`Part`)`` 必要。組成單一訊息的 `Part` 物件清單。訊息中的各個部分可以有不同的 MIME 類型。

`Content` 訊息至少必須包含一個 `Part`。

| JSON representation |
|---|
| ``` { "role": string, "parts": [ { object (`Part`) } ] } ``` |

## Part

一種資料類型，包含屬於多部分 `Content` 訊息的媒體。

`Part` 由具有相關資料類型的資料組成。`Part` 必須包含 `Part.data` 中可接受的類型之一。

對於非文字的媒體類型，若 `inlineData` 或 `fileData` 欄位填入原始位元組，`Part` 必須具有固定的 IANA MIME 類型，以識別媒體的類型與子類型。
欄位 `thought` `boolean` 選填。指出該 `part` 是否代表模型的思考過程或推理。
`thoughtSignature` `string (bytes format)` 選填。思考內容的不透明簽章，可在後續請求中重複使用。

Base64 編碼的字串。
`mediaResolution` ``object (`MediaResolution`)`` 每個部分的媒體解析度。輸入媒體的媒體解析度。
`mediaProcessing` ``enum (`MediaProcessing`)`` 選填。模型用來處理此部分媒體的策略。僅對影片部分有意義（`inlineData` 或 `fileData` 為影片 MIME 類型時）。非影片部分會忽略此欄位。
`toolCall` ``object (`ToolCall`)`` 選填。伺服器端工具呼叫。當模型預測應在伺服器上執行的工具呼叫時，便會填入此欄位。用戶端應將此訊息回傳給 API。
`toolResponse` ``object (`ToolResponse`)`` 選填。伺服器端 `ToolCall` 執行的輸出。用戶端會以執行對應 `ToolCall` 的結果填入此欄位。
`data` `Union type` 必要。具有相關資料類型的資料。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` `string` 選填。此部分的文字內容。從 VSCode Gemini Code Assist 擴充功能傳送時，對 @提及項目的參照會轉換為 Markdown 粗體文字。例如 `@my-repo` 會由 IDE 代理程式轉換為 `**my-repo**` 並傳送。
`inlineData` ``object (`Blob`)`` 選填。此部分的內嵌資料內容。可用於在請求中加入圖片、音訊或影片。
`fileData` ``object (`FileData`)`` 選填。此部分以 URI 為基礎的資料。可用於加入 Google Cloud Storage 中的檔案。
`functionCall` ``object (`FunctionCall`)`` 選填。模型傳回的預測函式呼叫。包含要呼叫的函式名稱，以及要傳遞給函式的引數。
`functionResponse` ``object (`FunctionResponse`)`` 選填。函式呼叫的結果。用於向模型提供其預測之函式呼叫的結果。
`executableCode` ``object (`ExecutableCode`)`` 選填。模型產生、預計要執行的程式碼。
`codeExecutionResult` ``object (`CodeExecutionResult`)`` 選填。執行 `ExecutableCode` 的結果。
互斥欄位結束。 `metadata` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `videoMetadata` ``object (`VideoMetadata`)`` 選填。影片中繼資料。只有在 inlineData 或 fileData 中提供影片資料時，才應指定中繼資料。
互斥欄位結束。

| JSON representation |
|---|
| ``` { "thought": boolean, "thoughtSignature": string, "mediaResolution": { object (`MediaResolution`) }, "mediaProcessing": enum (`MediaProcessing`), // data "text": string, "inlineData": { object (`Blob`) }, "fileData": { object (`FileData`) }, "functionCall": { object (`FunctionCall`) }, "functionResponse": { object (`FunctionResponse`) }, "executableCode": { object (`ExecutableCode`) }, "codeExecutionResult": { object (`CodeExecutionResult`) }, "toolCall": { object (`ToolCall`) }, "toolResponse": { object (`ToolResponse`) } // Union type // metadata "videoMetadata": { object (`VideoMetadata`) } // Union type } ``` |

## FileData

以 URI 為基礎的資料。

`FileData` 訊息包含指向特定媒體類型資料的 URI。用於表示儲存在 Google Cloud Storage 中的圖片、音訊和影片。
欄位 `mimeType` `string` 必要。來源資料的 IANA 標準 MIME 類型。
`fileUri` `string` 必要。Google Cloud Storage 中檔案的 URI。
`displayName` `string` 選填。檔案的顯示名稱。用於提供標籤或檔案名稱以區分檔案。

此欄位僅在提示詞管理的 `PromptMessage` 中傳回。僅在伺服器端工具（`codeExecution`、`googleSearch` 和 `urlContext`）啟用時，才會用於 Gemini 呼叫。

| JSON representation |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

## FunctionCall

模型傳回的預測 `FunctionCall`，包含代表 `FunctionDeclaration.name` 的字串，以及包含參數及其值的結構化 JSON 物件。
欄位 `id` `string` 選填。函式呼叫的唯一 ID。若已填入，用戶端會執行該 `functionCall`，並以相符的 `id` 傳回回應。
`name` `string` 選填。要呼叫的函式名稱。與 `FunctionDeclaration.name` 相符。
`args` ``object (`Struct` format)`` 選填。JSON 物件格式的函式參數與值。參數詳情請參閱 `FunctionDeclaration.parameters`。
`partialArgs[]` ``object (`PartialArg`)`` 選填。函式呼叫的部分引數值。若有提供，代表以增量方式串流的引數／欄位。
`willContinue` `boolean` 選填。是否為 FunctionCall 的最後一部分。若為 true，預期隨後會有目前 FunctionCall 的另一則部分訊息。

| JSON representation |
|---|
| ``` { "id": string, "name": string, "args": { object }, "partialArgs": [ { object (`PartialArg`) } ], "willContinue": boolean } ``` |

## PartialArg

函式呼叫的部分引數值。
欄位 `jsonPath` `string` 必要。正在串流之引數的 JSON Path（RFC 9535）。<https://datatracker.ietf.org/doc/html/rfc9535>。例如 "$.foo.bar\[0\].data"。
`willContinue` `boolean` 選填。是否不是相同 jsonPath 的最後一部分。若為 true，預期隨後會有目前 jsonPath 的另一則 PartialArg 訊息。
`delta` `Union type` 正在串流的欄位值差異。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `nullValue` `null` 選填。代表空值。
`numberValue` `number` 選填。代表雙精度浮點數值。
`stringValue` `string` 選填。代表字串值。
`boolValue` `boolean` 選填。代表布林值。
互斥欄位結束。

| JSON representation |
|---|
| ``` { "jsonPath": string, "willContinue": boolean, // delta "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean // Union type } ``` |

## FunctionResponse

從 `FunctionCall` 產生的結果輸出，包含代表 `FunctionDeclaration.name` 的字串，以及包含函式任何輸出的結構化 JSON 物件，會用作模型的上下文。其中應包含根據模型預測所進行之 `FunctionCall` 的結果。
欄位 `id` `string` 選填。此回應所對應之函式呼叫的 ID。由用戶端填入，以對應相符的函式呼叫 `id`。
`name` `string` 必要。要呼叫的函式名稱。與 `FunctionDeclaration.name` 和 `FunctionCall.name` 相符。
`response` ``object (`Struct` format)`` 必要。JSON 物件格式的函式回應。使用 "output" 鍵指定函式輸出，使用 "error" 鍵指定錯誤詳情（如有）。若未指定 "output" 與 "error" 鍵，則整個 "response" 會被視為函式輸出。
`parts[]` ``object (`FunctionResponsePart`)`` 選填。構成函式回應的有序 `Parts`。各部分可以有不同的 IANA MIME 類型。

| JSON representation |
|---|
| ``` { "id": string, "name": string, "response": { object }, "parts": [ { object (`FunctionResponsePart`) } ] } ``` |

## FunctionResponsePart

一種資料類型，包含屬於 `FunctionResponse` 訊息的媒體。

`FunctionResponsePart` 由具有相關資料類型的資料組成。`FunctionResponsePart` 只能包含 `FunctionResponsePart.data` 中可接受的類型之一。

若 `inlineData` 欄位填入原始位元組，`FunctionResponsePart` 必須具有固定的 IANA MIME 類型，以識別媒體的類型與子類型。
欄位 `mediaProcessing` ``enum (`MediaProcessing`)`` 選填。模型用來處理此部分媒體的策略。此欄位僅對影片部分有意義（`inlineData` 或 `fileData` 為影片 MIME 類型時）。非影片部分會忽略此欄位。
`data` `Union type` 函式回應部分的資料。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `inlineData` ``object (`FunctionResponseBlob`)`` 內嵌媒體位元組。
`fileData` ``object (`FunctionResponseFileData`)`` 以 URI 為基礎的資料。
互斥欄位結束。

| JSON representation |
|---|
| ``` { "mediaProcessing": enum (`MediaProcessing`), // data "inlineData": { object (`FunctionResponseBlob`) }, "fileData": { object (`FunctionResponseFileData`) } // Union type } ``` |

## FunctionResponseBlob

函式回應的原始媒體位元組。

文字不應以原始位元組傳送，請使用 'text' 欄位。
欄位 `mimeType` `string` 必要。來源資料的 IANA 標準 MIME 類型。
`data` `string (bytes format)` 必要。原始位元組。

Base64 編碼的字串。
`displayName` `string` 選填。Blob 的顯示名稱。

用於提供標籤或檔案名稱以區分 Blob，並從 `FunctionResponse.response` 參照該 Blob（例如透過 `{"$ref": "<displayName>"}`）。

| JSON representation |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

## FunctionResponseFileData

函式回應以 URI 為基礎的資料。
欄位 `mimeType` `string` 必要。來源資料的 IANA 標準 MIME 類型。
`fileUri` `string` 必要。URI。
`displayName` `string` 選填。檔案的顯示名稱。

用於提供標籤或檔案名稱以區分檔案資料，並從 `FunctionResponse.response` 參照該檔案（例如透過 `{"$ref": "<displayName>"}`）。

| JSON representation |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

## ExecutableCode

模型產生、預計要執行且結果會傳回模型的程式碼。

在使用 `CodeExecution` 工具時產生，程式碼會自動執行，並同時產生對應的 `CodeExecutionResult`。
欄位 `language` ``enum (`Language`)`` 必要。`code` 的程式語言。
`code` `string` 必要。要執行的程式碼。
`id` `string` 選填。`ExecutableCode` 部分的唯一識別碼。伺服器會傳回具有相符 `id` 的 `CodeExecutionResult`。

| JSON representation |
|---|
| ``` { "language": enum (`Language`), "code": string, "id": string } ``` |

## ToolCall

模型傳回的預測伺服器端 `ToolCall`。此訊息包含模型想要呼叫的工具相關資訊。用戶端不應執行此 `ToolCall`。相反地，用戶端應在後續回合中，於 `Content` 訊息內將此 `ToolCall` 連同對應的 `ToolResponse` 一併傳回 API。
欄位 `id` `string` 選填。工具呼叫的唯一識別碼。伺服器會傳回具有相符 `id` 的工具回應。
`toolType` ``enum (`ToolType`)`` 選填。所呼叫工具的類型。
`args` ``object (`Struct` format)`` 選填。工具呼叫引數。範例：{"arg1" : "value1", "arg2" : "value2" , ...}

| JSON representation |
|---|
| ``` { "id": string, "toolType": enum (`ToolType`), "args": { object } } ``` |

## ToolResponse

伺服器端 `ToolCall` 執行的輸出。此訊息包含由模型的 `ToolCall` 所啟動的工具呼叫結果。用戶端應在後續回合中，於 `Content` 訊息內將此 `ToolResponse` 連同對應的 `ToolCall` 一併傳回 API。
欄位 `id` `string` 選填。此回應所對應的工具呼叫識別碼。
`toolType` ``enum (`ToolType`)`` 選填。所呼叫工具的類型，與對應 `ToolCall` 中的 `toolType` 相符。
`response` ``object (`Struct` format)`` 選填。工具回應。

| JSON representation |
|---|
| ``` { "id": string, "toolType": enum (`ToolType`), "response": { object } } ``` |

## VideoMetadata

提供影片的中繼資料，包括剪輯的開始與結束偏移量，以及影格率。
欄位 `startOffset` ``string (`Duration` format)`` 選填。影片的開始偏移量。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。例如：`"3.5s"`。
`endOffset` ``string (`Duration` format)`` 選填。影片的結束偏移量。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。例如：`"3.5s"`。
`fps` `number` 選填。傳送給模型的影片影格率。若未指定，預設值為 1.0。有效範圍為 (0.0, 24.0]。

| JSON representation |
|---|
| ``` { "startOffset": string, "endOffset": string, "fps": number } ``` |

## MediaResolution

每個部分的媒體解析度。輸入媒體的媒體解析度。
欄位 `value` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `level` ``enum (`Level`)`` 用於指定媒體的 tokenization 品質。
互斥欄位結束。

| JSON representation |
|---|
| ``` { // value "level": enum (`Level`) // Union type } ``` |
