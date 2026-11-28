**Full name**: projects.locations.exampleStores.searchExamples

Search for similar Examples for given selection criteria.

### Endpoint

post `https://{service-endpoint}/v1beta1/{exampleStore}:searchExamples`   
Where `{service-endpoint}` is one of the [supported service endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### Path parameters

`exampleStore` `string` Required. The name of the ExampleStore resource that examples are retrieved from. Format: `projects/{project}/locations/{location}/exampleStores/{exampleStore}`

### Request body

The request body contains data with the following structure:
Fields `topK` `string (https://developers.google.com/discovery/v1/type-format format)` Optional. The number of similar examples to return.
`parameters` `Union type` The parameters to search for similar examples. This includes which value to use for similarity search and the filters that should be applied to the search. Filters limit which examples are considered as candidates for similarity search. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `storedContentsExampleParameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#StoredContentsExampleParameters`)`` The parameters of StoredContentsExamples to be searched.
End of mutually exclusive fields.

### Response body

Response message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#google.cloud.aiplatform.v1beta1.ExampleStoreService.SearchExamples`.

If successful, the response body contains data with the following structure:
Fields `results[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#SimilarExample`)`` The results of searching for similar examples.

| JSON representation |
|---|
| ``` { "results": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#SimilarExample`) } ] } ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `exampleStore` resource:

- `aiplatform.exampleStores.readExample`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).

## StoredContentsExampleParameters

The metadata filters that will be used to search StoredContentsExamples. If a field is unspecified, then no filtering for that field will be applied
Fields `functionNames` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter`)`` Optional. The function names for filtering.
`query` `Union type` The query to use to retrieve similar StoredContentsExamples. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `searchKey` `string` The exact search key to use for retrieval.
`contentSearchKey` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#ContentSearchKey`)`` The chat history to use to generate the search key for retrieval.
End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "functionNames": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter`) }, // query "searchKey": string, "contentSearchKey": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#ContentSearchKey`) } // Union type } ``` |

## ContentSearchKey

The chat history to use to generate the search key for retrieval.
Fields `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` Required. The conversation for generating a search key.
`searchKeyGenerationMethod` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchKeyGenerationMethod`)`` Required. The method of generating a search key.

| JSON representation |
|---|
| ``` { "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ], "searchKeyGenerationMethod": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchKeyGenerationMethod`) } } ``` |

## SimilarExample

The result of the similar example.
Fields `example` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`)`` The example that is similar to the searched query.
`similarityScore` `number` The similarity score of this example.

| JSON representation |
|---|
| ``` { "example": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`) }, "similarityScore": number } ``` |