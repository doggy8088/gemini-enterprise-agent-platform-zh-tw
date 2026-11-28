`Model`, this resource is available in Gemini Enterprise Agent Platform. You can deploy this
`Model` to an `Endpoint` and then send prediction requests to this resource.

Learn more about how to [Import models to Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt) and
[Request predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt).

## Model operators

The Google Cloud SDK includes the following operators related to the `Model` resource:


- [`ModelDeleteOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelDeleteOp)
- [`ModelExportOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelExportOp)
- [`ModelUploadOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelUploadOp)

<br />

## Endpoint operators

The Google Cloud SDK includes the following operators related to the `Endpoint` resource:


- [`EndpointCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.EndpointCreateOp)
- [`EndpointDeleteOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.EndpointDeleteOp)
- [`ModelDeployOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.ModelDeployOp)
- [`ModelUndeployOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.ModelUndeployOp)

<br />

## API reference

- For component reference, see the following
  [Google Cloud SDK reference](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/index.html) pages:

  - [Model components](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html)

  - [Endpoint components](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html)

- For Agent Platform API resource reference, see the following API reference pages:

  - [`model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) resource reference

  - [`endpoint`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt) resource reference

## Version history and release notes

To learn more about the version history and changes to the Google Cloud Pipeline Components SDK, see the [Google Cloud Pipeline Components SDK Release Notes](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html).

## Technical support contacts

If you have any questions, reach out to
[kubeflow-pipelines-components@google.com](mailto: kubeflow-pipelines-components@google.com).