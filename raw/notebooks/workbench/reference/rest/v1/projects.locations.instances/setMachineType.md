Updates the machine type of a single Instance.

### HTTP request

`PATCH https://notebooks.googleapis.com/v1/{name}:setMachineType`

### Path parameters

| Parameters ||
|---|---|
| `name` | `string` Required. Format: `projects/{projectId}/locations/{location}/instances/{instanceId}` Authorization requires the following [IAM](https://cloud.google.com/iam/docs/) permission on the specified resource `name`: - `notebooks.instances.setMachineType` |

### Request body

The request body contains data with the following structure:

| JSON representation |
|---|
| ``` { "machineType": string } ``` |

| Fields ||
|---|---|
| `machineType` | `string` Required. The [Compute Engine machine type](https://cloud.google.com/compute/docs/machine-resource). |

### Response body

If successful, the response body contains an instance of `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation`.

### Authorization scopes

Requires one of the following OAuth scopes:

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp).