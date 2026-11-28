# Method: sessions.create

**Full name**: projects.locations.reasoningEngines.sessions.create

Creates a new `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session`.

### Endpoint

post `https://{service-endpoint}/v1beta1/{parent}/sessions`   
Where `{service-endpoint}` is one of the [supported service endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### Path parameters

`parent` `string` Required. The resource name of the location to create the session in. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### Query parameters

`sessionId` `string` Optional. The user defined id to use for session, which will become the final component of the session resource name. If not provided, Agent Platform will generate a value for this id.

This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first and last characters must be a letter or number.

### Request body

The request body contains an instance of `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session`.

### Response body

If successful, the response body contains a newly created instance of `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation`.