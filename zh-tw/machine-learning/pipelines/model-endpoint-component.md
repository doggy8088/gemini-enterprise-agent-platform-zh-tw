---
title: "模型與端點元件"
original_title: "Model Endpoint Component"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-endpoint-component"
lastmod: "2026-11-20T00:25:09+00:00"
---

`Model`，這項資源可在 Gemini Enterprise Agent Platform 中使用。您可以將此 `Model` 部署到 `Endpoint`，然後向這項資源傳送預測請求。

進一步瞭解如何[將模型匯入 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)與[請求預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)。

## 模型運算子

Google Cloud SDK 包含下列與 `Model` 資源相關的運算子：


- [`ModelDeleteOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelDeleteOp)
- [`ModelExportOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelExportOp)
- [`ModelUploadOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelUploadOp)

<br />

## 端點運算子

Google Cloud SDK 包含下列與 `Endpoint` 資源相關的運算子：


- [`EndpointCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.EndpointCreateOp)
- [`EndpointDeleteOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.EndpointDeleteOp)
- [`ModelDeployOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.ModelDeployOp)
- [`ModelUndeployOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.ModelUndeployOp)

<br />

## API 參考

- 如需元件參考，請參閱下列 [Google Cloud SDK 參考](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/index.html)頁面：

  - [模型元件](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html)

  - [端點元件](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html)

- 如需 Agent Platform API 資源參考，請參閱下列 API 參考頁面：

  - [`model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) 資源參考

  - [`endpoint`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt) 資源參考

## 版本記錄與版本說明

如要進一步瞭解 Google Cloud Pipeline Components SDK 的版本記錄與變更，請參閱 [Google Cloud Pipeline Components SDK 版本說明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

## 技術支援聯絡資訊

如果您有任何問題，請聯絡
[kubeflow-pipelines-components@google.com](mailto: kubeflow-pipelines-components@google.com)。
