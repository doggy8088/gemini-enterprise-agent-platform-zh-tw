Fields `eventId` `string` The eventId token to be used to resume the interaction stream, from this event.
`event_type` `Union type` The event data. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `interactionCreatedEvent` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#InteractionCreatedSseEvent`)`` The interaction data, used for interaction.created events. Used when steps are enabled.
`interactionCompletedEvent` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#InteractionCompletedSseEvent`)`` The interaction data, used for interaction.completed events. Used when steps are enabled.
`interactionStatusUpdate` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#InteractionStatusUpdate`)`` The interaction status data, used for interaction.status_update events.
`contentStart
(deprecated)` ``object (`ContentStart`)``

> [!WARNING]
> This item is deprecated!

The content block start data, used for content.start events. Legacy content-based streaming event, used when steps are disabled.
`contentDelta
(deprecated)` ``object (`ContentDelta`)``

> [!WARNING]
> This item is deprecated!

The content block delta data, used for content.delta events. Legacy content-based streaming event, used when steps are disabled.
`contentStop
(deprecated)` ``object (`ContentStop`)``

> [!WARNING]
> This item is deprecated!

The content block stop data, used for content.stop events. Legacy content-based streaming event, used when steps are disabled.
`errorEvent` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ErrorEvent`)`` The error event data, used for error events.
`stepStart` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#StepStart`)`` The step start data, used for step.start events. Step-based streaming event, used when steps are enabled.
`stepDelta` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#StepDelta`)`` The step delta data, used for step.delta events. Step-based streaming event, used when steps are enabled.
`stepStop` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#StepStop`)`` The step stop data, used for step.stop events. Step-based streaming event, used when steps are enabled.
End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "eventId": string, // event_type "interactionCreatedEvent": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#InteractionCreatedSseEvent`) }, "interactionCompletedEvent": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#InteractionCompletedSseEvent`) }, "interactionStatusUpdate": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#InteractionStatusUpdate`) }, "contentStart": { object (`ContentStart`) }, "contentDelta": { object (`ContentDelta`) }, "contentStop": { object (`ContentStop`) }, "errorEvent": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ErrorEvent`) }, "stepStart": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#StepStart`) }, "stepDelta": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#StepDelta`) }, "stepStop": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#StepStop`) } // Union type } ``` |

## InteractionCreatedSseEvent

Server response confirming that a new interaction was created.
Fields `interaction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Interaction`)`` Required. Partial interaction resource emitted when the stream is created.

| JSON representation |
|---|
| ``` { "interaction": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Interaction`) } } ``` |

## InteractionCompletedSseEvent

Signals that the Interaction completed. Sent when the Interaction receives Complete/Cancel or naturally terminates. No more input can be sent to the Interaction after this.
Fields `interaction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Interaction`)`` Required. Partial completed interaction resource emitted at the end of the stream.

| JSON representation |
|---|
| ``` { "interaction": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Interaction`) } } ``` |

## InteractionStatusUpdate

Fields `interactionId` `string` `status` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Status`)``

| JSON representation |
|---|
| ``` { "interactionId": string, "status": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Status`) } ``` |

## ContentDeltaData

The delta content data for a content block.
Fields `type` `Union type` The type of the delta content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#TextDelta`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ImageDelta`)`` `audio` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#AudioDelta`)`` `document` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#DocumentDelta`)`` `video` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#VideoDelta`)`` `thoughtSummary` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ThoughtSummaryDelta`)`` `thoughtSignature` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ThoughtSignatureDelta`)`` `toolCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ToolCallDelta`)`` `toolResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ToolResultDelta`)`` `textAnnotation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#TextAnnotationDelta`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#TextDelta`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ImageDelta`) }, "audio": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#AudioDelta`) }, "document": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#DocumentDelta`) }, "video": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#VideoDelta`) }, "thoughtSummary": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ThoughtSummaryDelta`) }, "thoughtSignature": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ThoughtSignatureDelta`) }, "toolCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ToolCallDelta`) }, "toolResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ToolResultDelta`) }, "textAnnotation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#TextAnnotationDelta`) } // Union type } ``` |

## TextDelta

Fields `text` `string`

| JSON representation |
|---|
| ``` { "text": string } ``` |

## ImageDelta

Fields `mimeType` ``enum (`MimeType`)`` `resolution` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MediaResolution`)`` The resolution of the media.
`data_or_uri` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `data` `string (https://developers.google.com/discovery/v1/type-format format)` A base64-encoded string.
`uri` `string` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "mimeType": enum (`MimeType`), "resolution": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MediaResolution`), // data_or_uri "data": string, "uri": string // Union type } ``` |

## AudioDelta

Fields `mimeType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MimeType`)`` `sampleRate` `integer` The sample rate of the audio.
`channels` `integer` The number of audio channels.
`data_or_uri` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `data` `string (https://developers.google.com/discovery/v1/type-format format)` A base64-encoded string.
`uri` `string` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "mimeType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MimeType`), "sampleRate": integer, "channels": integer, // data_or_uri "data": string, "uri": string // Union type } ``` |

## DocumentDelta

Fields `mimeType` ``enum (`MimeType`)`` `data_or_uri` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `data` `string (https://developers.google.com/discovery/v1/type-format format)` A base64-encoded string.
`uri` `string` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "mimeType": enum (`MimeType`), // data_or_uri "data": string, "uri": string // Union type } ``` |

## VideoDelta

Fields `mimeType` ``enum (`MimeType`)`` `resolution` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MediaResolution`)`` The resolution of the media.
`data_or_uri` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `data` `string (https://developers.google.com/discovery/v1/type-format format)` A base64-encoded string.
`uri` `string` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "mimeType": enum (`MimeType`), "resolution": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MediaResolution`), // data_or_uri "data": string, "uri": string // Union type } ``` |

## ThoughtSummaryDelta

Fields `content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content`)`` A new summary item to be added to the thought.

| JSON representation |
|---|
| ``` { "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content`) } } ``` |

## ThoughtSignatureDelta

Fields `signature` `string (https://developers.google.com/discovery/v1/type-format format)` signature to match the backend source to be part of the generation.

A base64-encoded string.

| JSON representation |
|---|
| ``` { "signature": string } ``` |

## ToolCallDelta

Fields `id` `string` Required. A unique id for this specific tool call.
`signature` `string (https://developers.google.com/discovery/v1/type-format format)` A signature hash for backend validation.

A base64-encoded string.
`type` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `functionCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FunctionCallDelta`)`` `codeExecutionCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#CodeExecutionCallDelta`)`` `urlContextCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextCallDelta`)`` `googleSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchCallDelta`)`` `fileSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FileSearchCallDelta`)`` `googleMapsCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsCallDelta`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "id": string, "signature": string, // type "functionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FunctionCallDelta`) }, "codeExecutionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#CodeExecutionCallDelta`) }, "urlContextCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextCallDelta`) }, "googleSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchCallDelta`) }, "fileSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FileSearchCallDelta`) }, "googleMapsCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsCallDelta`) } // Union type } ``` |

## FunctionCallDelta

Fields `name` `string` `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Struct`)``

| JSON representation |
|---|
| ``` { "name": string, "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Struct`) } } ``` |

## CodeExecutionCallDelta

Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#CodeExecutionCallArguments`)``

| JSON representation |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#CodeExecutionCallArguments`) } } ``` |

## CodeExecutionCallArguments

The arguments to pass to the code execution.
Fields `language` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#Language`)`` Programming language of the `code`.
`code` `string` The code to be executed.

| JSON representation |
|---|
| ``` { "language": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#Language`), "code": string } ``` |

## Language

Supported programming languages for the generated code.

| Enums ||
|---|---|
| `LANGUAGE_UNSPECIFIED` | Unspecified language. This value should not be used. |
| `PYTHON` | Python \>= 3.10, with numpy and simpy available. |

## UrlContextCallDelta

Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextCallArguments`)``

| JSON representation |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextCallArguments`) } } ``` |

## UrlContextCallArguments

The arguments to pass to the URL context.
Fields `urls[]` `string` The URLs to fetch.

| JSON representation |
|---|
| ``` { "urls": [ string ] } ``` |

## GoogleSearchCallDelta

Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchCallArguments`)``

| JSON representation |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchCallArguments`) } } ``` |

## GoogleSearchCallArguments

The arguments to pass to Google Search.
Fields `queries[]` `string` Web search queries for the following-up web search.

| JSON representation |
|---|
| ``` { "queries": [ string ] } ``` |

## FileSearchCallDelta

This type has no fields.

## GoogleMapsCallDelta

Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsCallArguments`)`` The arguments to pass to the Google Maps tool.

| JSON representation |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsCallArguments`) } } ``` |

## GoogleMapsCallArguments

The arguments to pass to the Google Maps tool.
Fields `queries[]` `string` The queries to be executed.

| JSON representation |
|---|
| ``` { "queries": [ string ] } ``` |

## ToolResultDelta

Fields `callId` `string` Required. id to match the id from the function call block.
`signature` `string (https://developers.google.com/discovery/v1/type-format format)` A signature hash for backend validation.

A base64-encoded string.
`type` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `functionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FunctionResultDelta`)`` `codeExecutionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#CodeExecutionResultDelta`)`` `urlContextResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextResultDelta`)`` `googleSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchResultDelta`)`` `fileSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FileSearchResultDelta`)`` `googleMapsResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsResultDelta`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "callId": string, "signature": string, // type "functionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FunctionResultDelta`) }, "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#CodeExecutionResultDelta`) }, "urlContextResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextResultDelta`) }, "googleSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchResultDelta`) }, "fileSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FileSearchResultDelta`) }, "googleMapsResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsResultDelta`) } // Union type } ``` |

## FunctionResultDelta

Fields `name` `string` `isError` `boolean` `result` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Value`)``

| JSON representation |
|---|
| ``` { "name": string, "isError": boolean, "result": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Value`) } } ``` |

## CodeExecutionResultDelta

Fields `result` `string` `isError` `boolean`

| JSON representation |
|---|
| ``` { "result": string, "isError": boolean } ``` |

## UrlContextResultDelta

Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextResult`)`` `isError` `boolean`

| JSON representation |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextResult`) } ], "isError": boolean } ``` |

## UrlContextResult

The result of the URL context.
Fields `url` `string` The URL that was fetched.
`status` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#Status`)`` The status of the URL retrieval.

| JSON representation |
|---|
| ``` { "url": string, "status": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#Status`) } ``` |

## Status

The status of the URL retrieval.

| Enums ||
|---|---|
| `STATUS_UNSPECIFIED` | Unspecified status. This value should not be used. |
| `SUCCESS` | url retrieval is successful. |
| `ERROR` | url retrieval is failed due to error. |
| `PAYWALL` | url retrieval is failed because the content is behind paywall. |
| `UNSAFE` | url retrieval is failed because the content is unsafe. |

## GoogleSearchResultDelta

Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchResult`)`` `isError` `boolean`

| JSON representation |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchResult`) } ], "isError": boolean } ``` |

## GoogleSearchResult

The result of the Google Search.
Fields `searchSuggestions` `string` Web content snippet that can be embedded in a web page or an app webview.

| JSON representation |
|---|
| ``` { "searchSuggestions": string } ``` |

## FileSearchResultDelta

Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FileSearchResult`)``

| JSON representation |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FileSearchResult`) } ] } ``` |

## FileSearchResult

This type has no fields.
The result of the File Search.

## GoogleMapsResultDelta

Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsResult`)`` The results of the Google Maps.

| JSON representation |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsResult`) } ] } ``` |

## GoogleMapsResult

The result of the Google Maps.
Fields `places[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#Places`)`` The places that were found.
`widgetContextToken` `string` Resource name of the Google Maps widget context token.

| JSON representation |
|---|
| ``` { "places": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#Places`) } ], "widgetContextToken": string } ``` |

## Places

Fields `placeId` `string` The id of the place, in `places/{placeId}` format.
`name` `string` title of the place.
`url` `string` URI reference of the place.
`reviewSnippets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ReviewSnippet`)`` Snippets of reviews that are used to generate answers about the features of a given place in Google Maps.

| JSON representation |
|---|
| ``` { "placeId": string, "name": string, "url": string, "reviewSnippets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ReviewSnippet`) } ] } ``` |

## TextAnnotationDelta

Fields `annotations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Annotation`)`` Citation information for model-generated content.

| JSON representation |
|---|
| ``` { "annotations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Annotation`) } ] } ``` |

## ErrorEvent

Fields `error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Error`)``

| JSON representation |
|---|
| ``` { "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Error`) } } ``` |

## StepStart

Fields `index` `integer` `step` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Step`)``

| JSON representation |
|---|
| ``` { "index": integer, "step": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Step`) } } ``` |

## StepDelta

Fields `index` `integer` `delta` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#StepDeltaData`)``

| JSON representation |
|---|
| ``` { "index": integer, "delta": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#StepDeltaData`) } } ``` |

## StepDeltaData

Fields `type` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#TextDelta`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ImageDelta`)`` `audio` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#AudioDelta`)`` `document` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#DocumentDelta`)`` `video` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#VideoDelta`)`` `thoughtSummary` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ThoughtSummaryDelta`)`` `thoughtSignature` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ThoughtSignatureDelta`)`` `textAnnotationDelta` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#TextAnnotationDelta`)`` `argumentsDelta` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ArgumentsDelta`)`` `serverToolCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ServerToolCallDelta`)`` `serverToolResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ServerToolResultDelta`)`` `functionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FunctionResultDelta`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#TextDelta`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ImageDelta`) }, "audio": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#AudioDelta`) }, "document": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#DocumentDelta`) }, "video": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#VideoDelta`) }, "thoughtSummary": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ThoughtSummaryDelta`) }, "thoughtSignature": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ThoughtSignatureDelta`) }, "textAnnotationDelta": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#TextAnnotationDelta`) }, "argumentsDelta": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ArgumentsDelta`) }, "serverToolCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ServerToolCallDelta`) }, "serverToolResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#ServerToolResultDelta`) }, "functionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FunctionResultDelta`) } // Union type } ``` |

## ArgumentsDelta

Fields `arguments` `string`

| JSON representation |
|---|
| ``` { "arguments": string } ``` |

## ServerToolCallDelta

Fields `signature` `string (https://developers.google.com/discovery/v1/type-format format)` A signature hash for backend validation.

A base64-encoded string.
`type` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `codeExecutionCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#CodeExecutionCallDelta`)`` `urlContextCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextCallDelta`)`` `googleSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchCallDelta`)`` `fileSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FileSearchCallDelta`)`` `googleMapsCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsCallDelta`)`` `retrievalCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#RetrievalCallDelta`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "signature": string, // type "codeExecutionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#CodeExecutionCallDelta`) }, "urlContextCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextCallDelta`) }, "googleSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchCallDelta`) }, "fileSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FileSearchCallDelta`) }, "googleMapsCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsCallDelta`) }, "retrievalCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#RetrievalCallDelta`) } // Union type } ``` |

## RetrievalCallDelta

Used by Vertex Retrieval tools such as Parallel AI, Exa AI, Agent Platform Search, etc. RetrievalType decides which tool is used.
Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RetrievalStepArguments`)`` Required. The arguments to pass to the Retrieval tool.
`retrievalType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RetrievalType`)`` The type of retrieval tools.

| JSON representation |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RetrievalStepArguments`) }, "retrievalType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RetrievalType`) } ``` |

## ServerToolResultDelta

Fields `signature` `string (https://developers.google.com/discovery/v1/type-format format)` A signature hash for backend validation.

A base64-encoded string.
`type` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `codeExecutionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#CodeExecutionResultDelta`)`` `urlContextResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextResultDelta`)`` `googleSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchResultDelta`)`` `fileSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FileSearchResultDelta`)`` `googleMapsResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsResultDelta`)`` `retrievalResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#RetrievalResultDelta`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "signature": string, // type "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#CodeExecutionResultDelta`) }, "urlContextResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#UrlContextResultDelta`) }, "googleSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleSearchResultDelta`) }, "fileSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#FileSearchResultDelta`) }, "googleMapsResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#GoogleMapsResultDelta`) }, "retrievalResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/InteractionStreamingEvent#RetrievalResultDelta`) } // Union type } ``` |

## RetrievalResultDelta

Used by Vertex Retrieval tools such as Parallel AI, Exa AI, Agent Platform Search, etc. ToolResultDelta.type
Fields `isError` `boolean` Whether the retrieval resulted in an error.

| JSON representation |
|---|
| ``` { "isError": boolean } ``` |

## StepStop

Fields `index` `integer` `usage` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage`)`` Cumulative model usage stats from the start of the session.
`stepUsage` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage`)`` Model usage stats for this specific step.

| JSON representation |
|---|
| ``` { "index": integer, "usage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage`) }, "stepUsage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Usage`) } } ``` |