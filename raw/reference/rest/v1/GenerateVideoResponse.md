# GenerateVideoResponse

Generate video response.
Fields `generatedSamples[]
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

The cloud storage uris of the generated videos.
`raiMediaFilteredReasons[]` `string` Returns rai failure reasons if any.
`raiMediaFilteredCount` `integer` Returns if any videos were filtered due to RAI policies.

| JSON representation |
|---|
| ``` { "generatedSamples": [ string ], "raiMediaFilteredReasons": [ string ], "raiMediaFilteredCount": integer } ``` |