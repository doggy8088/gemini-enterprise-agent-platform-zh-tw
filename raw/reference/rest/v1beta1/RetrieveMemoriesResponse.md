Response message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/retrieve#google.cloud.aiplatform.v1beta1.MemoryBankService.RetrieveMemories`.
Fields `retrievedMemories[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveMemoriesResponse#RetrievedMemory`)`` The retrieved memories.
`nextPageToken` `string` A token that can be sent as `pageToken` to retrieve the next page. If this field is omitted, there are no subsequent pages. This token is not set if similarity search was used for retrieval.

| JSON representation |
|---|
| ``` { "retrievedMemories": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveMemoriesResponse#RetrievedMemory`) } ], "nextPageToken": string } ``` |

## RetrievedMemory

A retrieved memory.
Fields `memory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories#Memory`)`` The retrieved Memory.
`distance` `number` The distance between the query and the retrieved Memory. Smaller values indicate more similar memories. This is only set if similarity search was used for retrieval.

| JSON representation |
|---|
| ``` { "memory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.memoryBanks.memories#Memory`) }, "distance": number } ``` |