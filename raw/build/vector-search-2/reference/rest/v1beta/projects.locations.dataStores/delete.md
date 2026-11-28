* [Home](https://docs.cloud.google.com/)
* [Documentation](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API reference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

Send feedback

# Method: projects.locations.dataStores.delete Stay organized with collections Save and categorize content based on your preferences.



Deletes a single DataStore.

### HTTP request

`DELETE https://vectorsearch.googleapis.com/v1beta/{name}`

### Path parameters

| Parameters | |
| --- | --- |
| `name` | `string`  Required. Name of the resource |

### Query parameters

| Parameters | |
| --- | --- |
| `requestId` | `string`  Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request.  For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments.  The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `force` | `boolean`  Optional. If set to true, any Documents from this DataStore will also be deleted. (Otherwise, the request will only work if the DataStore has no Documents.) |
| `backingCollectionDeleted` | `boolean`  Optional. If set to true, the DataStore's auto-created backing Collection is torn down alongside the DataStore, force-deleting its DataObjects and Indexes. Defaults to false, retaining the Collection so its DataObjects keep serving. While a retained Collection exists, a DataStore with the same ID can't be created again. |

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Operation`.

### Authorization scopes

Requires one of the following OAuth scopes:

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`

For more information, see the [Authentication Overview](/docs/authentication#authorization-gcp).




Send feedback
