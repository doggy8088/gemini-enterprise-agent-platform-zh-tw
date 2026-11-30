---
title: "Content"
original_title: "Content"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content"
lastmod: "2026-09-10T16:36:42+00:00"
---

回應的內容。
欄位 `type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`)`` `audio` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#AudioContent`)`` `document` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#DocumentContent`)`` `video` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#VideoContent`)`` `thought
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ThoughtContent`)``

> [!WARNING]
> This item is deprecated!

`toolCall
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ToolCallContent`)``

> [!WARNING]
> This item is deprecated!

`toolResult
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ToolResultContent`)``

> [!WARNING]
> This item is deprecated!

互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`) }, "audio": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#AudioContent`) }, "document": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#DocumentContent`) }, "video": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#VideoContent`) }, "thought": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ThoughtContent`) }, "toolCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ToolCallContent`) }, "toolResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ToolResultContent`) } // Union type } ``` |

## TextContent

文字內容區塊。
欄位 `text` `string` 必填。文字內容。
`annotations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation`)`` 模型產生內容的引用資訊。

| JSON 表示法 |
|---|
| ``` { "text": string, "annotations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation`) } ] } ``` |

## ImageContent

圖片內容區塊。
欄位 `mimeTypeString` `string` 圖片的彈性 MIME 類型字串，取代 mimeType = 1。注意：GAOS 剖析器／序列化器中的專屬邏輯會將其對應至 "mimeType" JSON 鍵。
`resolution` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`)`` 媒體的解析度。
`data_or_uri` `Union type` 圖片內容。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` 圖片內容。

Base64 編碼的字串。
`uri` `string` 圖片的 URI。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeTypeString": string, "resolution": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`), // data_or_uri "data": string, "uri": string // Union type } ``` |

## AudioContent

音訊內容區塊。
欄位 `mimeTypeString` `string` 音訊的彈性 MIME 類型字串，取代 mimeType = 1。注意：GAOS 剖析器／序列化器中的專屬邏輯會將其對應至 "mimeType" JSON 鍵。
`channels` `integer` 音訊聲道的數量。
`sampleRate` `integer` 音訊的取樣率。
`data_or_uri` `Union type` 音訊內容。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` 音訊內容。

Base64 編碼的字串。
`uri` `string` 音訊的 URI。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeTypeString": string, "channels": integer, "sampleRate": integer, // data_or_uri "data": string, "uri": string // Union type } ``` |

## DocumentContent

文件內容區塊。
欄位 `mimeTypeString` `string` 文件的彈性 MIME 類型字串，取代 mimeType = 1。注意：GAOS 剖析器／序列化器中的專屬邏輯會將其對應至 "mimeType" JSON 鍵。
`data_or_uri` `Union type` 文件內容。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` 文件內容。

Base64 編碼的字串。
`uri` `string` 文件的 URI。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeTypeString": string, // data_or_uri "data": string, "uri": string // Union type } ``` |

## VideoContent

影片內容區塊。
欄位 `mimeTypeString` `string` 影片的彈性 MIME 類型字串，取代 mimeType = 1。注意：GAOS 剖析器／序列化器中的專屬邏輯會將其對應至 "mimeType" JSON 鍵。
`resolution` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`)`` 媒體的解析度。
`name` `string` 此內容區塊的使用者自訂名稱。模型可在最終回應中參照此名稱。
`data_or_uri` `Union type` 影片內容。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` 影片內容。

Base64 編碼的字串。
`uri` `string` 影片的 URI。
互斥欄位結束。 `processing` `Union type` 模型處理此影片以利理解的方式。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `processingType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Processing`)`` `processingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaProcessing`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeTypeString": string, "resolution": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`), "name": string, // data_or_uri "data": string, "uri": string // Union type // processing "processingType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Processing`), "processingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaProcessing`) } // Union type } ``` |

## ThoughtContent

> [!WARNING]
> This item is deprecated!

思考內容區塊。
欄位 `signature` `string (https://developers.google.com/discovery/v1/type-format format)` 用於比對後端來源以納入產生內容的簽章。

Base64 編碼的字串。
`summary[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ThoughtSummaryContent`)`` 思考內容的摘要。

| JSON 表示法 |
|---|
| ``` { "signature": string, "summary": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ThoughtSummaryContent`) } ] } ``` |

## ThoughtSummaryContent

欄位 `type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`) } // Union type } ``` |

## ToolCallContent

> [!WARNING]
> This item is deprecated!

工具呼叫內容。
欄位 `id` `string` 必填。此特定工具呼叫的唯一 ID。
`signature` `string (https://developers.google.com/discovery/v1/type-format format)` 用於後端驗證的簽章雜湊。

Base64 編碼的字串。
`type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `functionCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionCallContent`)`` `codeExecutionCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#CodeExecutionCallContent`)`` `urlContextCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#UrlContextCallContent`)`` `mcpServerToolCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#McpServerToolCallContent`)`` `googleSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleSearchCallContent`)`` `fileSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FileSearchCallContent`)`` `googleMapsCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleMapsCallContent`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "id": string, "signature": string, // type "functionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionCallContent`) }, "codeExecutionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#CodeExecutionCallContent`) }, "urlContextCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#UrlContextCallContent`) }, "mcpServerToolCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#McpServerToolCallContent`) }, "googleSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleSearchCallContent`) }, "fileSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FileSearchCallContent`) }, "googleMapsCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleMapsCallContent`) } // Union type } ``` |

## FunctionCallContent

> [!WARNING]
> This item is deprecated!

函式工具呼叫內容區塊。
欄位 `name` `string` 必填。要呼叫的工具名稱。
`arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)`` 必填。要傳遞給函式的引數。

| JSON 表示法 |
|---|
| ``` { "name": string, "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) } } ``` |

## CodeExecutionCallContent

> [!WARNING]
> This item is deprecated!

程式碼執行內容。
欄位 `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CodeExecutionCallArguments`)`` 必填。要傳遞給程式碼執行的引數。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CodeExecutionCallArguments`) } } ``` |

## UrlContextCallContent

> [!WARNING]
> This item is deprecated!

URL 上下文內容。
欄位 `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextCallArguments`)`` 必填。要傳遞給 URL 上下文的引數。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextCallArguments`) } } ``` |

## McpServerToolCallContent

MCPServer 工具呼叫內容。
欄位 `name` `string` 必填。已呼叫的工具名稱。
`serverName` `string` 必填。所使用的 MCP 伺服器名稱。
`arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)`` 必填。函式的引數 JSON 物件。

| JSON 表示法 |
|---|
| ``` { "name": string, "serverName": string, "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) } } ``` |

## GoogleSearchCallContent

> [!WARNING]
> This item is deprecated!

Google Search 內容。
欄位 `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchCallArguments`)`` 必填。要傳遞給 Google Search 的引數。
`searchType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchType`)`` 已啟用的搜尋接地類型。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchCallArguments`) }, "searchType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchType`) } ``` |

## FileSearchCallContent

此類型沒有欄位。

> [!WARNING]
> This item is deprecated!

File Search 內容。

## GoogleMapsCallContent

> [!WARNING]
> This item is deprecated!

Google Maps 內容。
欄位 `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsCallArguments`)`` 要傳遞給 Google Maps 工具的引數。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsCallArguments`) } } ``` |

## ToolResultContent

> [!WARNING]
> This item is deprecated!

工具結果內容。
欄位 `callId` `string` 必填。與函式呼叫區塊的 ID 相符的 ID。
`signature` `string (https://developers.google.com/discovery/v1/type-format format)` 用於後端驗證的簽章雜湊。

Base64 編碼的字串。
`type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `functionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultContent`)`` `codeExecutionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#CodeExecutionResultContent`)`` `urlContextResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#UrlContextResultContent`)`` `googleSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleSearchResultContent`)`` `mcpServerToolResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#McpServerToolResultContent`)`` `fileSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FileSearchResultContent`)`` `googleMapsResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleMapsResultContent`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "callId": string, "signature": string, // type "functionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultContent`) }, "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#CodeExecutionResultContent`) }, "urlContextResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#UrlContextResultContent`) }, "googleSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleSearchResultContent`) }, "mcpServerToolResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#McpServerToolResultContent`) }, "fileSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FileSearchResultContent`) }, "googleMapsResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleMapsResultContent`) } // Union type } ``` |

## FunctionResultContent

> [!WARNING]
> This item is deprecated!

函式工具結果內容區塊。
欄位 `name` `string` 已呼叫的工具名稱。
`isError` `boolean` 工具呼叫是否發生錯誤。
`result` `Union type` 工具呼叫的結果。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `structResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)`` `contentList` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontentList`)`` `stringResult` `string` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "isError": boolean, // result "structResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) }, "contentList": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontentList`) }, "stringResult": string // Union type } ``` |

## FunctionResultSubcontentList

欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontent`)``

| JSON 表示法 |
|---|
| ``` { "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontent`) } ] } ``` |

## FunctionResultSubcontent

欄位 `type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`) } // Union type } ``` |

## CodeExecutionResultContent

> [!WARNING]
> This item is deprecated!

程式碼執行結果內容。
欄位 `result` `string` 必填。程式碼執行的輸出。
`isError` `boolean` 程式碼執行是否發生錯誤。

| JSON 表示法 |
|---|
| ``` { "result": string, "isError": boolean } ``` |

## UrlContextResultContent

> [!WARNING]
> This item is deprecated!

URL 上下文結果內容。
欄位 `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextResult`)`` 必填。URL 上下文的結果。
`isError` `boolean` URL 上下文是否發生錯誤。

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextResult`) } ], "isError": boolean } ``` |

## GoogleSearchResultContent

> [!WARNING]
> This item is deprecated!

Google Search 結果內容。
欄位 `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchResult`)`` 必填。Google Search 的結果。
`isError` `boolean` Google Search 是否發生錯誤。

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchResult`) } ], "isError": boolean } ``` |

## McpServerToolResultContent

MCPServer 工具結果內容。
欄位 `name` `string` 此特定工具呼叫所呼叫的工具名稱。
`serverName` `string` 所使用的 MCP 伺服器名稱。
`result` `Union type` MCP 伺服器呼叫的輸出。可以是簡單文字或豐富內容。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `structResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)`` `contentList` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontentList`)`` `stringResult` `string` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "serverName": string, // result "structResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) }, "contentList": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontentList`) }, "stringResult": string // Union type } ``` |

## FileSearchResultContent

> [!WARNING]
> This item is deprecated!

File Search 結果內容。
欄位 `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FileSearchResult`)`` File Search 的結果。

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FileSearchResult`) } ] } ``` |

## GoogleMapsResultContent

> [!WARNING]
> This item is deprecated!

Google Maps 結果內容。
欄位 `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsResult`)`` 必填。Google Maps 的結果。

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsResult`) } ] } ``` |