Lists Runtimes in a given project and location.

### HTTP request

`GET https://notebooks.googleapis.com/v1/{parent}/runtimes`

### Path parameters

| Parameters ||
|---|---|
| `parent` | `string` Required. Format: `parent=projects/{projectId}/locations/{location}` Authorization requires the following [IAM](https://cloud.google.com/iam/docs/) permission on the specified resource `parent`: - `notebooks.runtimes.list` |

### Query parameters

| Parameters ||
|---|---|
| `pageSize` | `integer` Maximum return size of the list call. |
| `pageToken` | `string` A previous returned page token that can be used to continue listing from the last result. |
| `orderBy` | `string` Optional. Sort results. Supported values are "name", "name desc" or "" (unsorted). |
| `filter` | `string` Optional. List filter. |

### Request body

The request body must be empty.

### Response body

Response for listing Managed Notebook Runtimes.

If successful, the response body contains data with the following structure:

| JSON representation |
|---|
| ``` { "runtimes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Runtime`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

| Fields ||
|---|---|
| `runtimes[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Runtime`)`` A list of returned Runtimes. |
| `nextPageToken` | `string` Page token that can be used to continue listing from the last result in the next list call. |
| `unreachable[]` | `string` Locations that could not be reached. For example, `['us-west1', 'us-central1']`. A ListRuntimesResponse will only contain either runtimes or unreachables, |

### Authorization scopes

Requires one of the following OAuth scopes:

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp).