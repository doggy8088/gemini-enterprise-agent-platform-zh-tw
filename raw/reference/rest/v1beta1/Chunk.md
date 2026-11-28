Container for bytes-encoded data such as video frame, audio sample, or a complete binary/text data.
Fields `mimeType` `string` Required. Mime type of the chunk data. See <https://www.iana.org/assignments/media-types/media-types.xhtml> for the full list.
`data` `string (https://developers.google.com/discovery/v1/type-format format)` Required. The data in the chunk.

A base64-encoded string.
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk#Metadata`)`` Optional. metadata that is associated with the data in the payload.

| JSON representation |
|---|
| ``` { "mimeType": string, "data": string, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk#Metadata`) } } ``` |

## Metadata

metadata for a chunk.
Fields `attributes` `map (key: string, value: string (https://developers.google.com/discovery/v1/type-format format))` Optional. Attributes attached to the data. The keys have semantic conventions and the consumers of the attributes should know how to deserialize the value bytes based on the keys.

| JSON representation |
|---|
| ``` { "attributes": { string: string, ... } } ``` |