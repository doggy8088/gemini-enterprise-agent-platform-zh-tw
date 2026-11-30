---
title: "Step"
original_title: "Step"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Step"
lastmod: "2026-11-10T02:56:19+00:00"
---

互動中的一個步驟。
欄位 `type` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位： `thought` ``object (`ThoughtStep`)`` `toolCall` ``object (`ToolCallStep`)`` `toolResult` ``object (`ToolResultStep`)`` `userInput` ``object (`UserInputStep`)`` 請勿使用 -- 僅供第三方 JSON 使用
`modelOutput` ``object (`ModelOutputStep`)`` `text
(deprecated)` ``object (`LegacyTextContent`)``

> [!WARNING]
> This item is deprecated!

`image
(deprecated)` ``object (`LegacyImageContent`)``

> [!WARNING]
> This item is deprecated!

`audio
(deprecated)` ``object (`LegacyAudioContent`)``

> [!WARNING]
> This item is deprecated!

`document
(deprecated)` ``object (`LegacyDocumentContent`)``

> [!WARNING]
> This item is deprecated!

`video
(deprecated)` ``object (`LegacyVideoContent`)``

> [!WARNING]
> This item is deprecated!

互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // type "thought": { object (`ThoughtStep`) }, "toolCall": { object (`ToolCallStep`) }, "toolResult": { object (`ToolResultStep`) }, "userInput": { object (`UserInputStep`) }, "modelOutput": { object (`ModelOutputStep`) }, "text": { object (`LegacyTextContent`) }, "image": { object (`LegacyImageContent`) }, "audio": { object (`LegacyAudioContent`) }, "document": { object (`LegacyDocumentContent`) }, "video": { object (`LegacyVideoContent`) } // Union type } ``` |

## ThoughtStep

思考步驟。
欄位 `signature` `string (bytes format)` 用於後端驗證的簽章雜湊。

Base64 編碼的字串。
`summary[]` ``object (`Content`)`` 思考的摘要。

| JSON 表示法 |
|---|
| ``` { "signature": string, "summary": [ { object (`Content`) } ] } ``` |

## ToolCallStep

工具呼叫步驟。
欄位 `id` `string` 必填。此特定工具呼叫的唯一 ID。
`signature` `string (bytes format)` 用於後端驗證的簽章雜湊。

Base64 編碼的字串。
`type` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位： `functionCall` ``object (`FunctionCallStep`)`` `codeExecutionCall` ``object (`CodeExecutionCallStep`)`` `urlContextCall` ``object (`UrlContextCallStep`)`` `mcpServerToolCall` ``object (`McpServerToolCallStep`)`` `googleSearchCall` ``object (`GoogleSearchCallStep`)`` `fileSearchCall` ``object (`FileSearchCallStep`)`` `googleMapsCall` ``object (`GoogleMapsCallStep`)`` `retrievalCall` ``object (`RetrievalCallStep`)`` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "id": string, "signature": string, // type "functionCall": { object (`FunctionCallStep`) }, "codeExecutionCall": { object (`CodeExecutionCallStep`) }, "urlContextCall": { object (`UrlContextCallStep`) }, "mcpServerToolCall": { object (`McpServerToolCallStep`) }, "googleSearchCall": { object (`GoogleSearchCallStep`) }, "fileSearchCall": { object (`FileSearchCallStep`) }, "googleMapsCall": { object (`GoogleMapsCallStep`) }, "retrievalCall": { object (`RetrievalCallStep`) } // Union type } ``` |

## FunctionCallStep

函式工具呼叫步驟。
欄位 `name` `string` 必填。要呼叫的工具名稱。
`arguments` ``object (`Struct`)`` 必填。要傳遞給函式的引數。

| JSON 表示法 |
|---|
| ``` { "name": string, "arguments": { object (`Struct`) } } ``` |

## CodeExecutionCallStep

程式碼執行呼叫步驟。
欄位 `arguments` ``object (`CodeExecutionCallStepArguments`)`` 必填。要傳遞給程式碼執行的引數。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`CodeExecutionCallStepArguments`) } } ``` |

## CodeExecutionCallStepArguments

要傳遞給程式碼執行的引數。
欄位 `language` ``enum (`Language`)`` `code` 的程式設計語言。
`code` `string` 要執行的程式碼。

| JSON 表示法 |
|---|
| ``` { "language": enum (`Language`), "code": string } ``` |

## Language

產生程式碼支援的程式設計語言。

| Enums ||
|---|---|
| `LANGUAGE_UNSPECIFIED` | 未指定語言。不應使用此值。 |
| `PYTHON` | Python \>= 3.10, with numpy and simpy available. |

## UrlContextCallStep

網址內容呼叫步驟。
欄位 `arguments` ``object (`UrlContextCallStepArguments`)`` 必填。要傳遞給網址內容的引數。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`UrlContextCallStepArguments`) } } ``` |

## UrlContextCallStepArguments

要傳遞給網址內容的引數。
欄位 `urls[]` `string` 要擷取的網址。

| JSON 表示法 |
|---|
| ``` { "urls": [ string ] } ``` |

## McpServerToolCallStep

MCPServer 工具呼叫步驟。
欄位 `name` `string` 必填。已呼叫工具的名稱。
`serverName` `string` 必填。所使用 MCP 伺服器的名稱。
`arguments` ``object (`Struct`)`` 必填。函式的 JSON 引數物件。

| JSON 表示法 |
|---|
| ``` { "name": string, "serverName": string, "arguments": { object (`Struct`) } } ``` |

## GoogleSearchCallStep

Google 搜尋呼叫步驟。
欄位 `arguments` ``object (`GoogleSearchCallStepArguments`)`` 必填。要傳遞給 Google 搜尋的引數。
`searchType` ``enum (`SearchType`)`` 已啟用的搜尋接地類型。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`GoogleSearchCallStepArguments`) }, "searchType": enum (`SearchType`) } ``` |

## GoogleSearchCallStepArguments

要傳遞給 Google 搜尋的引數。
欄位 `queries[]` `string` 後續網路搜尋的網路搜尋查詢。

| JSON 表示法 |
|---|
| ``` { "queries": [ string ] } ``` |

## FileSearchCallStep

此類型沒有欄位。
檔案搜尋呼叫步驟。

## GoogleMapsCallStep

Google 地圖呼叫步驟。
欄位 `arguments` ``object (`GoogleMapsCallStepArguments`)`` 要傳遞給 Google 地圖工具的引數。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`GoogleMapsCallStepArguments`) } } ``` |

## GoogleMapsCallStepArguments

要傳遞給 Google 地圖工具的引數。
欄位 `queries[]` `string` 要執行的查詢。

| JSON 表示法 |
|---|
| ``` { "queries": [ string ] } ``` |

## RetrievalCallStep

擷取呼叫步驟。供 Vertex Retrieval 工具使用，例如 Parallel AI、Exa AI、Agent Platform Search 等。由 RetrievalType 決定使用哪個工具。
欄位 `arguments` ``object (`RetrievalStepArguments`)`` 必填。要傳遞給擷取工具的引數。
`retrievalType` ``enum (`RetrievalType`)`` 擷取工具的類型。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`RetrievalStepArguments`) }, "retrievalType": enum (`RetrievalType`) } ``` |

## ToolResultStep

工具結果步驟。
欄位 `callId` `string` 必填。與函式呼叫區塊中的 ID 相符的 ID。
`signature` `string (bytes format)` 用於後端驗證的簽章雜湊。

Base64 編碼的字串。
`type` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位： `functionResult` ``object (`FunctionResultStep`)`` `codeExecutionResult` ``object (`CodeExecutionResultStep`)`` `urlContextResult` ``object (`UrlContextResultStep`)`` `googleSearchResult` ``object (`GoogleSearchResultStep`)`` `mcpServerToolResult` ``object (`McpServerToolResultStep`)`` `fileSearchResult` ``object (`FileSearchResultStep`)`` `googleMapsResult` ``object (`GoogleMapsResultStep`)`` `retrievalResult` ``object (`RetrievalResultStep`)`` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "callId": string, "signature": string, // type "functionResult": { object (`FunctionResultStep`) }, "codeExecutionResult": { object (`CodeExecutionResultStep`) }, "urlContextResult": { object (`UrlContextResultStep`) }, "googleSearchResult": { object (`GoogleSearchResultStep`) }, "mcpServerToolResult": { object (`McpServerToolResultStep`) }, "fileSearchResult": { object (`FileSearchResultStep`) }, "googleMapsResult": { object (`GoogleMapsResultStep`) }, "retrievalResult": { object (`RetrievalResultStep`) } // Union type } ``` |

## FunctionResultStep

函式工具呼叫的結果。
欄位 `name` `string` 已呼叫工具的名稱。
`isError` `boolean` 工具呼叫是否導致錯誤。
`result` ``object (`Value`)`` 必填。工具呼叫的結果。

| JSON 表示法 |
|---|
| ``` { "name": string, "isError": boolean, "result": { object (`Value`) } } ``` |

## CodeExecutionResultStep

程式碼執行結果步驟。
欄位 `isError` `boolean` 程式碼執行是否導致錯誤。
`output` `Union type` 程式碼執行的輸出。 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位： `result` `string` 必填。程式碼執行的輸出。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "isError": boolean, // output "result": string // Union type } ``` |

## UrlContextResultStep

網址內容結果步驟。
欄位 `result[]` ``object (`UrlContextResultItem`)`` 必填。網址內容的結果。
`isError` `boolean` 網址內容是否導致錯誤。

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`UrlContextResultItem`) } ], "isError": boolean } ``` |

## UrlContextResultItem

網址內容的結果。
欄位 `url` `string` 已擷取的網址。
`status` ``enum (`Status`)`` 網址擷取的狀態。

| JSON 表示法 |
|---|
| ``` { "url": string, "status": enum (`Status`) } ``` |

## Status

網址擷取的狀態。

| Enums ||
|---|---|
| `STATUS_UNSPECIFIED` |   |
| `SUCCESS` |   |
| `ERROR` |   |
| `PAYWALL` |   |
| `UNSAFE` |   |

## GoogleSearchResultStep

Google 搜尋結果步驟。
欄位 `result[]` ``object (`GoogleSearchResultItem`)`` 必填。Google 搜尋的結果。
`isError` `boolean` Google 搜尋是否導致錯誤。

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`GoogleSearchResultItem`) } ], "isError": boolean } ``` |

## GoogleSearchResultItem

Google 搜尋的結果。
欄位 `searchSuggestions` `string` 可嵌入網頁或應用程式 webview 的網路內容片段。

| JSON 表示法 |
|---|
| ``` { "searchSuggestions": string } ``` |

## McpServerToolResultStep

MCPServer 工具結果步驟。
欄位 `name` `string` 此特定工具呼叫所呼叫工具的名稱。
`serverName` `string` 所使用 MCP 伺服器的名稱。
`result` ``object (`Value`)`` 必填。MCP 伺服器呼叫的輸出。可以是簡單文字或豐富內容。

| JSON 表示法 |
|---|
| ``` { "name": string, "serverName": string, "result": { object (`Value`) } } ``` |

## FileSearchResultStep

此類型沒有欄位。
檔案搜尋結果步驟。

## GoogleMapsResultStep

Google 地圖結果步驟。
欄位 `result[]` ``object (`GoogleMapsResultItem`)``

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`GoogleMapsResultItem`) } ] } ``` |

## GoogleMapsResultItem

Google 地圖的結果。
欄位 `places[]` ``object (`GoogleMapsResultPlaces`)`` `widgetContextToken` `string`

| JSON 表示法 |
|---|
| ``` { "places": [ { object (`GoogleMapsResultPlaces`) } ], "widgetContextToken": string } ``` |

## GoogleMapsResultPlaces

欄位 `placeId` `string` `name` `string` `url` `string` `reviewSnippets[]` ``object (`ReviewSnippet`)``

| JSON 表示法 |
|---|
| ``` { "placeId": string, "name": string, "url": string, "reviewSnippets": [ { object (`ReviewSnippet`) } ] } ``` |

## RetrievalResultStep

Vertex Retrieval 結果步驟。供 Vertex Retrieval 工具使用，例如 Parallel AI、Exa AI、Agent Platform Search 等。
欄位 `isError` `boolean` 擷取是否導致錯誤。

| JSON 表示法 |
|---|
| ``` { "isError": boolean } ``` |

## UserInputStep

使用者提供的輸入。
欄位 `content` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位： `contentList` ``object (`ContentList`)`` 此步驟的內容。Content 物件的陣列。
`contentString` `string` 此步驟的內容。單一字串。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // content "contentList": { object (`ContentList`) }, "contentString": string // Union type } ``` |

## ModelOutputStep

模型產生的輸出。
欄位 `content[]` ``object (`Content`)`` `error
(deprecated)` ``object (`Status`)``

> [!WARNING]
> This item is deprecated!

失敗或取消時，作業的錯誤結果。

| JSON 表示法 |
|---|
| ``` { "content": [ { object (`Content`) } ], "error": { object (`Status`) } } ``` |