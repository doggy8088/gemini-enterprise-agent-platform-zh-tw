---
title: "InteractionStreamingEvent"
original_title: "InteractionStreamingEvent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent"
lastmod: "2026-09-26T03:40:45+00:00"
---

欄位 `eventId` `string` 用於從此事件繼續互動串流的 eventId token。
`event_type` `Union type` 事件資料。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `interactionStartEvent
(deprecated)` ``object (`InteractionStartEvent`)``

> [!WARNING]
> This item is deprecated!

互動資料，用於 interaction.start 事件。舊版事件，在停用步驟時使用。
`interactionCompleteEvent
(deprecated)` ``object (`InteractionCompleteEvent`)``

> [!WARNING]
> This item is deprecated!

互動資料，用於 interaction.complete 事件。舊版事件，在停用步驟時使用。
`interactionCreatedEvent` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#InteractionCreatedSseEvent`)`` 互動資料，用於 interaction.created 事件。在啟用步驟時使用。
`interactionCompletedEvent` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#InteractionCompletedSseEvent`)`` 互動資料，用於 interaction.completed 事件。在啟用步驟時使用。
`interactionStatusUpdate` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#InteractionStatusUpdate`)`` 互動狀態資料，用於 interaction.status_update 事件。
`contentStart
(deprecated)` ``object (`ContentStart`)``

> [!WARNING]
> This item is deprecated!

內容區塊開始資料，用於 content.start 事件。舊版以內容為基礎的串流事件，在停用步驟時使用。
`contentDelta
(deprecated)` ``object (`ContentDelta`)``

> [!WARNING]
> This item is deprecated!

內容區塊差異資料，用於 content.delta 事件。舊版以內容為基礎的串流事件，在停用步驟時使用。
`contentStop
(deprecated)` ``object (`ContentStop`)``

> [!WARNING]
> This item is deprecated!

內容區塊停止資料，用於 content.stop 事件。舊版以內容為基礎的串流事件，在停用步驟時使用。
`errorEvent` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ErrorEvent`)`` 錯誤事件資料，用於錯誤事件。
`stepStart` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#StepStart`)`` 步驟開始資料，用於 step.start 事件。以步驟為基礎的串流事件，在啟用步驟時使用。
`stepDelta` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#StepDelta`)`` 步驟差異資料，用於 step.delta 事件。以步驟為基礎的串流事件，在啟用步驟時使用。
`stepStop` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#StepStop`)`` 步驟停止資料，用於 step.stop 事件。以步驟為基礎的串流事件，在啟用步驟時使用。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "eventId": string, // event_type "interactionStartEvent": { object (`InteractionStartEvent`) }, "interactionCompleteEvent": { object (`InteractionCompleteEvent`) }, "interactionCreatedEvent": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#InteractionCreatedSseEvent`) }, "interactionCompletedEvent": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#InteractionCompletedSseEvent`) }, "interactionStatusUpdate": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#InteractionStatusUpdate`) }, "contentStart": { object (`ContentStart`) }, "contentDelta": { object (`ContentDelta`) }, "contentStop": { object (`ContentStop`) }, "errorEvent": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ErrorEvent`) }, "stepStart": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#StepStart`) }, "stepDelta": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#StepDelta`) }, "stepStop": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#StepStop`) } // Union type } ``` |

## InteractionCreatedSseEvent

確認已建立新互動的伺服器回應。
欄位 `interaction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Interaction`)`` 必填。在串流建立時發出的部分互動資源。

| JSON 表示法 |
|---|
| ``` { "interaction": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Interaction`) } } ``` |

## InteractionCompletedSseEvent

表示 Interaction 已完成。在 Interaction 收到 Complete／Cancel 或自然終止時傳送。此後無法再向 Interaction 傳送輸入。
欄位 `interaction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Interaction`)`` 必填。在串流結束時發出的部分已完成互動資源。

| JSON 表示法 |
|---|
| ``` { "interaction": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Interaction`) } } ``` |

## InteractionStatusUpdate

欄位 `interactionId` `string` `status` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Status`)``

| JSON 表示法 |
|---|
| ``` { "interactionId": string, "status": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Status`) } ``` |

## ContentDeltaData

內容區塊的差異內容資料。
欄位 `type` `Union type` 差異內容的類型。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#TextDelta`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ImageDelta`)`` `audio` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#AudioDelta`)`` `document` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#DocumentDelta`)`` `video` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#VideoDelta`)`` `thoughtSummary` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ThoughtSummaryDelta`)`` `thoughtSignature` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ThoughtSignatureDelta`)`` `toolCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ToolCallDelta`)`` `toolResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ToolResultDelta`)`` `textAnnotation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#TextAnnotationDelta`)`` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#TextDelta`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ImageDelta`) }, "audio": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#AudioDelta`) }, "document": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#DocumentDelta`) }, "video": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#VideoDelta`) }, "thoughtSummary": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ThoughtSummaryDelta`) }, "thoughtSignature": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ThoughtSignatureDelta`) }, "toolCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ToolCallDelta`) }, "toolResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ToolResultDelta`) }, "textAnnotation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#TextAnnotationDelta`) } // Union type } ``` |

## TextDelta

欄位 `text` `string`

| JSON 表示法 |
|---|
| ``` { "text": string } ``` |

## ImageDelta

欄位 `mimeType` ``enum (`MimeType`)`` `resolution` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`)`` 媒體的解析度。
`data_or_uri` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` Base64 編碼的字串。
`uri` `string` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "mimeType": enum (`MimeType`), "resolution": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`), // data_or_uri "data": string, "uri": string // Union type } ``` |

## AudioDelta

Fields `mimeType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MimeType`)`` `rate
(deprecated)` `integer`

> [!WARNING]
> This item is deprecated!

已淘汰。請改用 sampleRate。此值會被忽略。
`sampleRate` `integer` 音訊的取樣率。
`channels` `integer` 音訊聲道的數量。
`data_or_uri` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` Base64 編碼的字串。
`uri` `string` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "mimeType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MimeType`), "rate": integer, "sampleRate": integer, "channels": integer, // data_or_uri "data": string, "uri": string // Union type } ``` |

## DocumentDelta

欄位 `mimeType` ``enum (`MimeType`)`` `data_or_uri` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` Base64 編碼的字串。
`uri` `string` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "mimeType": enum (`MimeType`), // data_or_uri "data": string, "uri": string // Union type } ``` |

## VideoDelta

欄位 `mimeType` ``enum (`MimeType`)`` `resolution` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`)`` 媒體的解析度。
`data_or_uri` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` Base64 編碼的字串。
`uri` `string` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "mimeType": enum (`MimeType`), "resolution": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`), // data_or_uri "data": string, "uri": string // Union type } ``` |

## ThoughtSummaryDelta

欄位 `content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content`)`` 要加入思考的新摘要項目。

| JSON 表示法 |
|---|
| ``` { "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content`) } } ``` |

## ThoughtSignatureDelta

欄位 `signature` `string (https://developers.google.com/discovery/v1/type-format format)` 用於比對後端來源以納入產生的簽章。

Base64 編碼的字串。

| JSON 表示法 |
|---|
| ``` { "signature": string } ``` |

## ToolCallDelta

欄位 `id` `string` 必填。此特定工具呼叫的唯一 ID。
`signature` `string (https://developers.google.com/discovery/v1/type-format format)` 用於後端驗證的簽章雜湊。

Base64 編碼的字串。
`type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `functionCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FunctionCallDelta`)`` `codeExecutionCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#CodeExecutionCallDelta`)`` `urlContextCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#UrlContextCallDelta`)`` `googleSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleSearchCallDelta`)`` `mcpServerToolCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#McpServerToolCallDelta`)`` `fileSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FileSearchCallDelta`)`` `googleMapsCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleMapsCallDelta`)`` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "id": string, "signature": string, // type "functionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FunctionCallDelta`) }, "codeExecutionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#CodeExecutionCallDelta`) }, "urlContextCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#UrlContextCallDelta`) }, "googleSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleSearchCallDelta`) }, "mcpServerToolCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#McpServerToolCallDelta`) }, "fileSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FileSearchCallDelta`) }, "googleMapsCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleMapsCallDelta`) } // Union type } ``` |

## FunctionCallDelta

欄位 `name` `string` `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)``

| JSON 表示法 |
|---|
| ``` { "name": string, "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) } } ``` |

## CodeExecutionCallDelta

Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CodeExecutionCallArguments`)``

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CodeExecutionCallArguments`) } } ``` |

## UrlContextCallDelta

Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextCallArguments`)``

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextCallArguments`) } } ``` |

## GoogleSearchCallDelta

Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchCallArguments`)``

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchCallArguments`) } } ``` |

## McpServerToolCallDelta

Fields `name` `string` `serverName` `string` `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)``

| JSON 表示法 |
|---|
| ``` { "name": string, "serverName": string, "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) } } ``` |

## FileSearchCallDelta

此型別沒有任何欄位。

## GoogleMapsCallDelta

欄位 `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsCallArguments`)`` 要傳遞給 Google Maps 工具的引數。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsCallArguments`) } } ``` |

## ToolResultDelta

欄位 `callId` `string` 必填。與函式呼叫區塊中的 ID 相符的 ID。
`signature` `string (https://developers.google.com/discovery/v1/type-format format)` 用於後端驗證的簽章雜湊。

Base64 編碼的字串。
`type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `functionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FunctionResultDelta`)`` `codeExecutionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#CodeExecutionResultDelta`)`` `urlContextResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#UrlContextResultDelta`)`` `googleSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleSearchResultDelta`)`` `mcpServerToolResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#McpServerToolResultDelta`)`` `fileSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FileSearchResultDelta`)`` `googleMapsResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleMapsResultDelta`)`` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "callId": string, "signature": string, // type "functionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FunctionResultDelta`) }, "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#CodeExecutionResultDelta`) }, "urlContextResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#UrlContextResultDelta`) }, "googleSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleSearchResultDelta`) }, "mcpServerToolResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#McpServerToolResultDelta`) }, "fileSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FileSearchResultDelta`) }, "googleMapsResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleMapsResultDelta`) } // Union type } ``` |

## FunctionResultDelta

欄位 `name` `string` `isError` `boolean` `result` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Value`)``

| JSON 表示法 |
|---|
| ``` { "name": string, "isError": boolean, "result": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Value`) } } ``` |

## CodeExecutionResultDelta

欄位 `result` `string` `isError` `boolean`

| JSON 表示法 |
|---|
| ``` { "result": string, "isError": boolean } ``` |

## UrlContextResultDelta

Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextResult`)`` `isError` `boolean`

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextResult`) } ], "isError": boolean } ``` |

## GoogleSearchResultDelta

Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchResult`)`` `isError` `boolean`

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchResult`) } ], "isError": boolean } ``` |

## McpServerToolResultDelta

Fields `name` `string` `serverName` `string` `result` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Value`)``

| JSON 表示法 |
|---|
| ``` { "name": string, "serverName": string, "result": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Value`) } } ``` |

## FileSearchResultDelta

Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FileSearchResult`)``

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FileSearchResult`) } ] } ``` |

## GoogleMapsResultDelta

欄位 `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsResult`)`` Google Maps 的結果。

| JSON 表示法 |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsResult`) } ] } ``` |

## TextAnnotationDelta

欄位 `annotations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation`)`` 模型產生內容的引用資訊。

| JSON 表示法 |
|---|
| ``` { "annotations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation`) } ] } ``` |

## ErrorEvent

欄位 `error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Error`)``

| JSON 表示法 |
|---|
| ``` { "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Error`) } } ``` |

## StepStart

欄位 `index` `integer` `step` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Step`)``

| JSON 表示法 |
|---|
| ``` { "index": integer, "step": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Step`) } } ``` |

## StepDelta

欄位 `index` `integer` `delta` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#StepDeltaData`)``

| JSON 表示法 |
|---|
| ``` { "index": integer, "delta": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#StepDeltaData`) } } ``` |

## StepDeltaData

欄位 `type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#TextDelta`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ImageDelta`)`` `audio` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#AudioDelta`)`` `document` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#DocumentDelta`)`` `video` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#VideoDelta`)`` `thoughtSummary` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ThoughtSummaryDelta`)`` `thoughtSignature` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ThoughtSignatureDelta`)`` `textAnnotationDelta` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#TextAnnotationDelta`)`` `argumentsDelta` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ArgumentsDelta`)`` `serverToolCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ServerToolCallDelta`)`` `serverToolResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ServerToolResultDelta`)`` `functionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FunctionResultDelta`)`` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#TextDelta`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ImageDelta`) }, "audio": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#AudioDelta`) }, "document": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#DocumentDelta`) }, "video": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#VideoDelta`) }, "thoughtSummary": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ThoughtSummaryDelta`) }, "thoughtSignature": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ThoughtSignatureDelta`) }, "textAnnotationDelta": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#TextAnnotationDelta`) }, "argumentsDelta": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ArgumentsDelta`) }, "serverToolCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ServerToolCallDelta`) }, "serverToolResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#ServerToolResultDelta`) }, "functionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FunctionResultDelta`) } // Union type } ``` |

## ArgumentsDelta

欄位 `arguments` `string`

| JSON 表示法 |
|---|
| ``` { "arguments": string } ``` |

## ServerToolCallDelta

欄位 `signature` `string (https://developers.google.com/discovery/v1/type-format format)` 用於後端驗證的簽章雜湊。

Base64 編碼的字串。
`type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `codeExecutionCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#CodeExecutionCallDelta`)`` `urlContextCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#UrlContextCallDelta`)`` `googleSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleSearchCallDelta`)`` `mcpServerToolCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#McpServerToolCallDelta`)`` `fileSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FileSearchCallDelta`)`` `googleMapsCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleMapsCallDelta`)`` `retrievalCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#RetrievalCallDelta`)`` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "signature": string, // type "codeExecutionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#CodeExecutionCallDelta`) }, "urlContextCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#UrlContextCallDelta`) }, "googleSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleSearchCallDelta`) }, "mcpServerToolCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#McpServerToolCallDelta`) }, "fileSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FileSearchCallDelta`) }, "googleMapsCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleMapsCallDelta`) }, "retrievalCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#RetrievalCallDelta`) } // Union type } ``` |

## RetrievalCallDelta

供 Vertex Retrieval 工具使用，例如 Parallel AI、Exa AI、Agent Platform Search 等。RetrievalType 決定使用哪個工具。
欄位 `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrievalStepArguments`)`` 必填。要傳遞給 Retrieval 工具的引數。
`retrievalType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrievalType`)`` 檢索工具的類型。

| JSON 表示法 |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrievalStepArguments`) }, "retrievalType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrievalType`) } ``` |

## ServerToolResultDelta

欄位 `signature` `string (https://developers.google.com/discovery/v1/type-format format)` 用於後端驗證的簽章雜湊。

Base64 編碼的字串。
`type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `codeExecutionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#CodeExecutionResultDelta`)`` `urlContextResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#UrlContextResultDelta`)`` `googleSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleSearchResultDelta`)`` `mcpServerToolResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#McpServerToolResultDelta`)`` `fileSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FileSearchResultDelta`)`` `googleMapsResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleMapsResultDelta`)`` `retrievalResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#RetrievalResultDelta`)`` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "signature": string, // type "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#CodeExecutionResultDelta`) }, "urlContextResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#UrlContextResultDelta`) }, "googleSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleSearchResultDelta`) }, "mcpServerToolResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#McpServerToolResultDelta`) }, "fileSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#FileSearchResultDelta`) }, "googleMapsResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#GoogleMapsResultDelta`) }, "retrievalResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent#RetrievalResultDelta`) } // Union type } ``` |

## RetrievalResultDelta

供 Vertex Retrieval 工具使用，例如 Parallel AI、Exa AI、Agent Platform Search 等。ToolResultDelta.type
欄位 `isError` `boolean` 檢索是否發生錯誤。

| JSON 表示法 |
|---|
| ``` { "isError": boolean } ``` |

## StepStop

欄位 `index` `integer` `usage` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Usage`)`` 從工作階段開始累計的模型用量統計資料。
`stepUsage` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Usage`)`` 此特定步驟的模型用量統計資料。

| JSON 表示法 |
|---|
| ``` { "index": integer, "usage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Usage`) }, "stepUsage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Usage`) } } ``` |