Defines a direct source of memories that should be uploaded to Memory Bank with consolidation.
Fields `directMemories[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectMemoriesSource#DirectMemory`)`` Required. The direct memories to upload to Memory Bank. At most 5 direct memories are allowed per request.

| JSON representation |
|---|
| ``` { "directMemories": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectMemoriesSource#DirectMemory`) } ] } ``` |

## DirectMemory

A direct memory to upload to Memory Bank.
Fields `fact` `string` Required. The fact to consolidate with existing memories.

| JSON representation |
|---|
| ``` { "fact": string } ``` |