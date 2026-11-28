* [Home](https://docs.cloud.google.com/)
* [Documentation](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API reference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

Send feedback

# Method: projects.locations.dataStores.list Stay organized with collections Save and categorize content based on your preferences.



Lists DataStores in a given project and location.

### HTTP request

`GET https://vectorsearch.googleapis.com/v1beta/{parent}/dataStores`

### Path parameters

| Parameters | |
| --- | --- |
| `parent` | `string`  Required. Parent value for ListDataStoresRequest. |

### Query parameters

| Parameters | |
| --- | --- |
| `pageSize` | `integer`  Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | `string`  Optional. A token identifying a page of results the server should return. |
| `filter` | `string`  Optional. Filtering results |
| `orderBy` | `string`  Optional. Hint for how to order the results |

### Request body

The request body must be empty.

### Response body

Message for response to listing DataStores.

If successful, the response body contains data with the following structure:

| JSON representation |
| --- |
| ``` {   "dataStores": [     {       object (DataStore)     }   ],   "nextPageToken": string,   "unreachable": [     string   ] } ``` |

| Fields | |
| --- | --- |
| `dataStores[]` | `object (DataStore)`  The list of DataStore |
| `nextPageToken` | `string`  A token identifying a page of results the server should return. |
| `unreachable[]` | `string`  Unordered list. Locations that could not be reached. |

### Authorization scopes

Requires one of the following OAuth scopes:

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`
* `https://www.googleapis.com/auth/vectorsearch.readonly`

For more information, see the [Authentication Overview](/docs/authentication#authorization-gcp).




Send feedback
