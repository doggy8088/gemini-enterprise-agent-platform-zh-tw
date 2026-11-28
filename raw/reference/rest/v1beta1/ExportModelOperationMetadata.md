# ExportModelOperationMetadata

Details of `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/export#google.cloud.aiplatform.v1beta1.ModelService.ExportModel` operation.
Fields `genericMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`)`` The common part of the operation metadata.
`outputInfo` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExportModelOperationMetadata#OutputInfo`)`` Output only. Information further describing the output of this Model export.

| JSON representation |
|---|
| ``` { "genericMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`) }, "outputInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExportModelOperationMetadata#OutputInfo`) } } ``` |

## OutputInfo

Further describes the output of the ExportModel. Supplements `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/export#OutputConfig`.
Fields `artifactOutputUri` `string` Output only. If the Model artifact is being exported to Google Cloud Storage this is the full path of the directory created, into which the Model files are being written to.
`imageOutputUri` `string` Output only. If the Model image is being exported to Google Artifact Registry this is the full path of the image created.

| JSON representation |
|---|
| ``` { "artifactOutputUri": string, "imageOutputUri": string } ``` |