**Full name**: media.upload

Upload a file into a RagCorpus.

### Endpoint

- Upload URI, for media upload requests:  
post `https://{service-endpoint}/upload/v1beta1/{parent}/ragFiles:upload`
- Metadata URI, for metadata-only requests:  
post `https://{service-endpoint}/v1beta1/{parent}/ragFiles:upload` Where `{service-endpoint}` is one of the [supported service endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### Path parameters

`parent` `string` Required. The name of the RagCorpus resource into which to upload the file. Format: `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`

### Request body

The request body contains data with the following structure:
Fields `ragFile` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#RagFile`)`` Required. The RagFile to upload.
`uploadRagFileConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload#UploadRagFileConfig`)`` Required. The config for the RagFiles to be uploaded into the RagCorpus. `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload#google.cloud.aiplatform.v1beta1.VertexRagDataService.UploadRagFile`.

### Response body

Response message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload#google.cloud.aiplatform.v1beta1.VertexRagDataService.UploadRagFile`.

If successful, the response body contains data with the following structure:
Fields `result` `Union type` The result of the upload. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `ragFile` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#RagFile`)`` The RagFile that had been uploaded into the RagCorpus.
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` The error that occurred while processing the RagFile.
End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { // result "ragFile": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#RagFile`) }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } // Union type } ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.ragFiles.upload`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).

## UploadRagFileConfig

Config for uploading RagFile.
Fields `ragFileChunkingConfig
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileChunkingConfig`)``

> [!WARNING]
> This item is deprecated!

Specifies the size and overlap of chunks after uploading RagFile.
`ragFileTransformationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileTransformationConfig`)`` Specifies the transformation config for RagFiles.
`ragFileMetadataConfig
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileMetadataConfig`)``

> [!WARNING]
> This item is deprecated!

Optional. Specifies the metadata config for RagFiles. Including paths for metadata schema and metadata. Alteratively, inline metadata schema and metadata can be provided. Deprecated: Not in use.
`ragFileParsingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileParsingConfig`)`` Optional. Specifies the parsing config for RagFiles. RAG will use the default parser if this field is not set.

| JSON representation |
|---|
| ``` { "ragFileChunkingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileChunkingConfig`) }, "ragFileTransformationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileTransformationConfig`) }, "ragFileMetadataConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileMetadataConfig`) }, "ragFileParsingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileParsingConfig`) } } ``` |