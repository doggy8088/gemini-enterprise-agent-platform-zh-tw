**Full name**: projects.locations.exampleStores.fetchExamples

Get Examples from the Example Store.

### Endpoint

post `https://{service-endpoint}/v1beta1/{exampleStore}:fetchExamples`   
Where `{service-endpoint}` is one of the [supported service endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### Path parameters

`exampleStore` `string` Required. The name of the ExampleStore resource that the examples should be fetched from. Format: `projects/{project}/locations/{location}/exampleStores/{exampleStore}`

### Request body

The request body contains data with the following structure:
Fields `pageSize` `integer` Optional. The maximum number of examples to return. The service may return fewer than this value. If unspecified, at most 100 examples will be returned.
`pageToken` `string` Optional. The `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/fetchExamples#body.FetchExamplesResponse.FIELDS.next_page_token` value returned from a previous list \[ExampleStoreService.FetchExamplesResponse\]\[\] call.
`exampleIds[]` `string` Optional. Example IDs to fetch. If both metadata filters and Example IDs are specified, then both id and metadata filtering will be applied.
`metadata_filter` `Union type` The example type-specific filters to be applied to the fetch operation. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `storedContentsExampleFilter` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/StoredContentsExampleFilter`)`` The metadata filters for StoredContentsExamples.
End of mutually exclusive fields.

### Response body

Response message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/fetchExamples#google.cloud.aiplatform.v1beta1.ExampleStoreService.FetchExamples`.

If successful, the response body contains data with the following structure:
Fields `examples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`)`` The examples in the Example Store that satisfy the metadata filters.
`nextPageToken` `string` A token, which can be sent as `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/fetchExamples#body.request_body.FIELDS.page_token` to retrieve the next page. Absence of this field indicates there are no subsequent pages.

| JSON representation |
|---|
| ``` { "examples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`) } ], "nextPageToken": string } ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `exampleStore` resource:

- `aiplatform.exampleStores.readExample`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).