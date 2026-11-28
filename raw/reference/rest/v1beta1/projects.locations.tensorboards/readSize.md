# Method: tensorboards.readSize

**Full name**: projects.locations.tensorboards.readSize

Returns the storage size for a given TensorBoard instance.

### Endpoint

get `https://{service-endpoint}/v1beta1/{tensorboard}:readSize`   
Where `{service-endpoint}` is one of the [supported service endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### Path parameters

`tensorboard` `string` Required. The name of the Tensorboard resource. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}`

### Request body

The request body must be empty.

### Response body

Response message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readSize#google.cloud.aiplatform.v1beta1.TensorboardService.ReadTensorboardSize`.

If successful, the response body contains data with the following structure:
Fields `storageSizeByte` `string (https://developers.google.com/discovery/v1/type-format format)` Payload storage size for the TensorBoard

| JSON representation |
|---|
| ``` { "storageSizeByte": string } ``` |