The content of the response.
Fields `type` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`)`` `audio` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#AudioContent`)`` `document` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#DocumentContent`)`` `video` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#VideoContent`)`` `thought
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

End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`) }, "audio": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#AudioContent`) }, "document": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#DocumentContent`) }, "video": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#VideoContent`) }, "thought": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ThoughtContent`) }, "toolCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ToolCallContent`) }, "toolResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ToolResultContent`) } // Union type } ``` |

## TextContent

A text content block.
Fields `text` `string` Required. The text content.
`annotations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation`)`` Citation information for model-generated content.

| JSON representation |
|---|
| ``` { "text": string, "annotations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation`) } ] } ``` |

## ImageContent

An image content block.
Fields `mimeTypeString` `string` Flexible MIME type string of the image, superseding mimeType = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mimeType" JSON key.
`resolution` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`)`` The resolution of the media.
`data_or_uri` `Union type` The image content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `data` `string (https://developers.google.com/discovery/v1/type-format format)` The image content.

A base64-encoded string.
`uri` `string` The URI of the image.
End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "mimeTypeString": string, "resolution": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`), // data_or_uri "data": string, "uri": string // Union type } ``` |

## AudioContent

An audio content block.
Fields `mimeTypeString` `string` Flexible MIME type string of the audio, superseding mimeType = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mimeType" JSON key.
`channels` `integer` The number of audio channels.
`sampleRate` `integer` The sample rate of the audio.
`data_or_uri` `Union type` The audio content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `data` `string (https://developers.google.com/discovery/v1/type-format format)` The audio content.

A base64-encoded string.
`uri` `string` The URI of the audio.
End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "mimeTypeString": string, "channels": integer, "sampleRate": integer, // data_or_uri "data": string, "uri": string // Union type } ``` |

## DocumentContent

A document content block.
Fields `mimeTypeString` `string` Flexible MIME type string of the document, superseding mimeType = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mimeType" JSON key.
`data_or_uri` `Union type` The document content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `data` `string (https://developers.google.com/discovery/v1/type-format format)` The document content.

A base64-encoded string.
`uri` `string` The URI of the document.
End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "mimeTypeString": string, // data_or_uri "data": string, "uri": string // Union type } ``` |

## VideoContent

A video content block.
Fields `mimeTypeString` `string` Flexible MIME type string of the video, superseding mimeType = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mimeType" JSON key.
`resolution` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`)`` The resolution of the media.
`name` `string` A user-defined name for this content block. Can be referenced by the model in the final response.
`data_or_uri` `Union type` The video content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `data` `string (https://developers.google.com/discovery/v1/type-format format)` The video content.

A base64-encoded string.
`uri` `string` The URI of the video.
End of mutually exclusive fields. `processing` `Union type` How the model processes this video for understanding. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `processingType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Processing`)`` `processingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaProcessing`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "mimeTypeString": string, "resolution": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaResolution`), "name": string, // data_or_uri "data": string, "uri": string // Union type // processing "processingType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Processing`), "processingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaProcessing`) } // Union type } ``` |

## ThoughtContent

> [!WARNING]
> This item is deprecated!

A thought content block.
Fields `signature` `string (https://developers.google.com/discovery/v1/type-format format)` signature to match the backend source to be part of the generation.

A base64-encoded string.
`summary[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ThoughtSummaryContent`)`` A summary of the thought.

| JSON representation |
|---|
| ``` { "signature": string, "summary": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ThoughtSummaryContent`) } ] } ``` |

## ThoughtSummaryContent

Fields `type` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`) } // Union type } ``` |

## ToolCallContent

> [!WARNING]
> This item is deprecated!

Tool call content.
Fields `id` `string` Required. A unique id for this specific tool call.
`signature` `string (https://developers.google.com/discovery/v1/type-format format)` A signature hash for backend validation.

A base64-encoded string.
`type` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `functionCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionCallContent`)`` `codeExecutionCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#CodeExecutionCallContent`)`` `urlContextCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#UrlContextCallContent`)`` `mcpServerToolCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#McpServerToolCallContent`)`` `googleSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleSearchCallContent`)`` `fileSearchCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FileSearchCallContent`)`` `googleMapsCall` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleMapsCallContent`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "id": string, "signature": string, // type "functionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionCallContent`) }, "codeExecutionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#CodeExecutionCallContent`) }, "urlContextCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#UrlContextCallContent`) }, "mcpServerToolCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#McpServerToolCallContent`) }, "googleSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleSearchCallContent`) }, "fileSearchCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FileSearchCallContent`) }, "googleMapsCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleMapsCallContent`) } // Union type } ``` |

## FunctionCallContent

> [!WARNING]
> This item is deprecated!

A function tool call content block.
Fields `name` `string` Required. The name of the tool to call.
`arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)`` Required. The arguments to pass to the function.

| JSON representation |
|---|
| ``` { "name": string, "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) } } ``` |

## CodeExecutionCallContent

> [!WARNING]
> This item is deprecated!

code execution content.
Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CodeExecutionCallArguments`)`` Required. The arguments to pass to the code execution.

| JSON representation |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CodeExecutionCallArguments`) } } ``` |

## UrlContextCallContent

> [!WARNING]
> This item is deprecated!

URL context content.
Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextCallArguments`)`` Required. The arguments to pass to the URL context.

| JSON representation |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextCallArguments`) } } ``` |

## McpServerToolCallContent

MCPServer tool call content.
Fields `name` `string` Required. The name of the tool which was called.
`serverName` `string` Required. The name of the used MCP server.
`arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)`` Required. The JSON object of arguments for the function.

| JSON representation |
|---|
| ``` { "name": string, "serverName": string, "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) } } ``` |

## GoogleSearchCallContent

> [!WARNING]
> This item is deprecated!

Google Search content.
Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchCallArguments`)`` Required. The arguments to pass to Google Search.
`searchType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchType`)`` The type of search grounding enabled.

| JSON representation |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchCallArguments`) }, "searchType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchType`) } ``` |

## FileSearchCallContent

This type has no fields.

> [!WARNING]
> This item is deprecated!

File Search content.

## GoogleMapsCallContent

> [!WARNING]
> This item is deprecated!

Google Maps content.
Fields `arguments` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsCallArguments`)`` The arguments to pass to the Google Maps tool.

| JSON representation |
|---|
| ``` { "arguments": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsCallArguments`) } } ``` |

## ToolResultContent

> [!WARNING]
> This item is deprecated!

Tool result content.
Fields `callId` `string` Required. id to match the id from the function call block.
`signature` `string (https://developers.google.com/discovery/v1/type-format format)` A signature hash for backend validation.

A base64-encoded string.
`type` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `functionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultContent`)`` `codeExecutionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#CodeExecutionResultContent`)`` `urlContextResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#UrlContextResultContent`)`` `googleSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleSearchResultContent`)`` `mcpServerToolResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#McpServerToolResultContent`)`` `fileSearchResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FileSearchResultContent`)`` `googleMapsResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleMapsResultContent`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "callId": string, "signature": string, // type "functionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultContent`) }, "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#CodeExecutionResultContent`) }, "urlContextResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#UrlContextResultContent`) }, "googleSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleSearchResultContent`) }, "mcpServerToolResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#McpServerToolResultContent`) }, "fileSearchResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FileSearchResultContent`) }, "googleMapsResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#GoogleMapsResultContent`) } // Union type } ``` |

## FunctionResultContent

> [!WARNING]
> This item is deprecated!

A function tool result content block.
Fields `name` `string` The name of the tool that was called.
`isError` `boolean` Whether the tool call resulted in an error.
`result` `Union type` The result of the tool call. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `structResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)`` `contentList` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontentList`)`` `stringResult` `string` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "name": string, "isError": boolean, // result "structResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) }, "contentList": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontentList`) }, "stringResult": string // Union type } ``` |

## FunctionResultSubcontentList

Fields `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontent`)``

| JSON representation |
|---|
| ``` { "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontent`) } ] } ``` |

## FunctionResultSubcontent

Fields `type` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`)`` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#TextContent`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#ImageContent`) } // Union type } ``` |

## CodeExecutionResultContent

> [!WARNING]
> This item is deprecated!

code execution result content.
Fields `result` `string` Required. The output of the code execution.
`isError` `boolean` Whether the code execution resulted in an error.

| JSON representation |
|---|
| ``` { "result": string, "isError": boolean } ``` |

## UrlContextResultContent

> [!WARNING]
> This item is deprecated!

URL context result content.
Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextResult`)`` Required. The results of the URL context.
`isError` `boolean` Whether the URL context resulted in an error.

| JSON representation |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/UrlContextResult`) } ], "isError": boolean } ``` |

## GoogleSearchResultContent

> [!WARNING]
> This item is deprecated!

Google Search result content.
Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchResult`)`` Required. The results of the Google Search.
`isError` `boolean` Whether the Google Search resulted in an error.

| JSON representation |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleSearchResult`) } ], "isError": boolean } ``` |

## McpServerToolResultContent

MCPServer tool result content.
Fields `name` `string` name of the tool which is called for this specific tool call.
`serverName` `string` The name of the used MCP server.
`result` `Union type` The output from the MCP server call. Can be simple text or rich content. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `structResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)`` `contentList` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontentList`)`` `stringResult` `string` End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "name": string, "serverName": string, // result "structResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) }, "contentList": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content#FunctionResultSubcontentList`) }, "stringResult": string // Union type } ``` |

## FileSearchResultContent

> [!WARNING]
> This item is deprecated!

File Search result content.
Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FileSearchResult`)`` The results of the File Search.

| JSON representation |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FileSearchResult`) } ] } ``` |

## GoogleMapsResultContent

> [!WARNING]
> This item is deprecated!

Google Maps result content.
Fields `result[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsResult`)`` Required. The results of the Google Maps.

| JSON representation |
|---|
| ``` { "result": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsResult`) } ] } ``` |