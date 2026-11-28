# Method: ragDataSchemas.delete

**Full name**: projects.locations.ragCorpora.ragDataSchemas.delete

Deletes a RagDataSchema.

### Endpoint

delete `https://{service-endpoint}/v1beta1/{name}`   
Where `{service-endpoint}` is one of the [supported service endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### Path parameters

`name` `string` Required. The name of the RagDataSchema resource to be deleted. Format: `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}/ragDataSchemas/{ragDataSchema}`

### Request body

The request body must be empty.

### Response body

If successful, the response body is an empty JSON object.