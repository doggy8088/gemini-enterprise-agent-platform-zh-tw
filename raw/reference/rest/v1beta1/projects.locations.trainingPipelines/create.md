**Full name**: projects.locations.trainingPipelines.create

Creates a TrainingPipeline. A created TrainingPipeline right away will be attempted to be run.

### Endpoint

post `https://{service-endpoint}/v1beta1/{parent}/trainingPipelines`   
Where `{service-endpoint}` is one of the [supported service endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### Path parameters

`parent` `string` Required. The resource name of the Location to create the TrainingPipeline in. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline`.

### Response body

If successful, the response body contains a newly created instance of `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.trainingPipelines.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).