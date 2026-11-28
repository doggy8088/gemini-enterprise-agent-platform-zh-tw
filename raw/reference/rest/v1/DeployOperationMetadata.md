# DeployOperationMetadata

Runtime operation information for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/deploy#google.cloud.aiplatform.v1.ModelGardenService.Deploy`.
Fields `genericMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenericOperationMetadata`)`` The operation generic information.
`publisherModel` `string` Output only. The name of the model resource.
`destination` `string` Output only. The resource name of the Location to deploy the model in. Format: `projects/{project}/locations/{location}`
`projectNumber` `string (https://developers.google.com/discovery/v1/type-format format)` Output only. The project number where the deploy model request is sent.
`modelId` `string` Output only. The model id to be used at query time.

| JSON representation |
|---|
| ``` { "genericMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenericOperationMetadata`) }, "publisherModel": string, "destination": string, "projectNumber": string, "modelId": string } ``` |