* [Home](https://docs.cloud.google.com/)
* [Documentation](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API reference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

Send feedback

# Method: projects.locations.dataStores.documents.get Stay organized with collections Save and categorize content based on your preferences.



Gets a Document.

### HTTP request

`GET https://vectorsearch.googleapis.com/v1beta/{name}`

### Path parameters

| Parameters | |
| --- | --- |
| `name` | `string`  Required. The name of the Document resource. Format: `projects/{project}/locations/{location}/dataStores/{dataStore}/documents/{document}` |

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Document`.

### Authorization scopes

Requires one of the following OAuth scopes:

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`
* `https://www.googleapis.com/auth/vectorsearch.readonly`

For more information, see the [Authentication Overview](/docs/authentication#authorization-gcp).




Send feedback
