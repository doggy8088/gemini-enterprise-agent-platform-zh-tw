Lists environments in a project.

### HTTP request

`GET https://notebooks.googleapis.com/v1/{parent}/environments`

### Path parameters

| Parameters ||
|---|---|
| `parent` | `string` Required. Format: `projects/{projectId}/locations/{location}` Authorization requires the following [IAM](https://cloud.google.com/iam/docs/) permission on the specified resource `parent`: - `notebooks.environments.list` |

### Query parameters

| Parameters ||
|---|---|
| `pageSize` | `integer` Maximum return size of the list call. |
| `pageToken` | `string` A previous returned page token that can be used to continue listing from the last result. |

### Request body

The request body must be empty.

### Response body

Response for listing environments.

If successful, the response body contains data with the following structure:

| JSON representation |
|---|
| ``` { "environments": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments#Environment`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

| Fields ||
|---|---|
| `environments[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments#Environment`)`` A list of returned environments. |
| `nextPageToken` | `string` A page token that can be used to continue listing from the last result in the next list call. |
| `unreachable[]` | `string` Locations that could not be reached. |

### Authorization scopes

Requires one of the following OAuth scopes:

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp).