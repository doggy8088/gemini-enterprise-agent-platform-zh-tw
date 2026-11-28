For the purpose of tracking resources and for functionality across the
Google Cloud Pipeline Components, a set of standard Vertex ML Metadata artifact types are
defined. These first-party artifacts types are defined by Google Cloud Pipeline Components.

| Artifact type | Description |
|---|---|
| `google.VertexModel` | An artifact representing a Gemini Enterprise Agent Platform [`Model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) resource |
| `google.VertexEndpoint` | An artifact representing a Gemini Enterprise Agent Platform [`Endpoint`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt) resource |
| `google.VertexBatchPredictionJob` | An artifact representing a Gemini Enterprise Agent Platform [`BatchPredictionJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt) resource |
| `google.VertexDataset` | An artifact representing a Gemini Enterprise Agent Platform [`Dataset`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets.md.txt) resource |
| `google.BQMLModel` | An artifact representing a BigQuery ML [`Model`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/models.md.txt) resource |
| `google.BQTable` | An artifact representing a BigQuery [`Table`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tables.md.txt) resource |
| `google.UnmanagedContainerModel` | An artifact representing an [`UnmanagedContainerModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt#unmanagedcontainermodel) resource |

For more information about using ML metadata artifacts, see [Consume or produce artifacts in your component](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-components.md.txt#consume_or_produce_artifacts_in_your_component).