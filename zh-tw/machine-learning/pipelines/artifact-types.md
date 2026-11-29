---
title: "成品類型"
original_title: "Artifact Types"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/artifact-types"
lastmod: "2026-11-20T00:25:38+00:00"
---

為了追蹤資源，以及在 Google Cloud Pipeline Components 之間實現各項功能，我們定義了一組標準的 Vertex ML Metadata 成品類型。這些第一方成品類型由 Google Cloud Pipeline Components 定義。

| 成品類型 | 說明 |
|---|---|
| `google.VertexModel` | 代表 Gemini Enterprise Agent Platform [`Model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) 資源的成品 |
| `google.VertexEndpoint` | 代表 Gemini Enterprise Agent Platform [`Endpoint`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt) 資源的成品 |
| `google.VertexBatchPredictionJob` | 代表 Gemini Enterprise Agent Platform [`BatchPredictionJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt) 資源的成品 |
| `google.VertexDataset` | 代表 Gemini Enterprise Agent Platform [`Dataset`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets.md.txt) 資源的成品 |
| `google.BQMLModel` | 代表 BigQuery ML [`Model`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/models.md.txt) 資源的成品 |
| `google.BQTable` | 代表 BigQuery [`Table`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tables.md.txt) 資源的成品 |
| `google.UnmanagedContainerModel` | 代表 [`UnmanagedContainerModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt#unmanagedcontainermodel) 資源的成品 |

如需進一步瞭解如何使用 ML 中繼資料成品，請參閱[在您的元件中使用或產生成品](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-components.md.txt#consume_or_produce_artifacts_in_your_component)。
