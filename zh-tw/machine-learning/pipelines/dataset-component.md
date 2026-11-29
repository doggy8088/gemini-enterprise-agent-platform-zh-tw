---
title: "資料集元件"
original_title: "Dataset component"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/dataset-component"
lastmod: "2026-11-20T00:25:38+00:00"
---

資料集運算子可為在 Gemini Enterprise Agent Platform 中訓練 AutoML 模型準備資料。如要進一步瞭解特定資料類型的資料集資訊，請參閱 [Train and use your own models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt)。如需瞭解 Agent Platform 中的 AutoML 訓練資訊，請參閱 [AutoML training documentation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt#automl)。如需瞭解與 AutoML 模型與工作流程相關的 Google Cloud Pipeline Components 資訊，請參閱 [Gemini Enterprise Agent Platform AutoML components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/vertex-automl-component.md.txt)。

Google Cloud SDK 提供下列與 AutoML `dataset` 資源管理相關的運算子：


- [`GetVertexDatasetOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.GetVertexDatasetOp)
- [`ImageDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.ImageDatasetCreateOp)
- [`ImageDatasetExportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.ImageDatasetExportDataOp)
- [`ImageDatasetImportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.ImageDatasetImportDataOp)
- [`TabularDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TabularDatasetCreateOp)
- [`TabularDatasetExportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TabularDatasetExportDataOp)
- [`TextDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TextDatasetCreateOp)
- [`TextDatasetExportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TextDatasetExportDataOp)
- [`TextDatasetImportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TextDatasetImportDataOp)
- [`TimeSeriesDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TimeSeriesDatasetCreateOp)
- [`TimeSeriesDatasetExportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TimeSeriesDatasetExportDataOp)

<br />

## API 參考

- 如需資料集元件參考，請參閱
  [Dataset 元件的 Google Cloud SDK 參考](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html)。

- 如需 Agent Platform API 參考，請參閱下列 API 參考頁面：

  - [`Dataset` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets.md.txt)

  - [`TrainingPipeline` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt)

## 教學課程

- [瞭解如何使用 Google Cloud 管道元件，透過 Gemini Enterprise Agent Platform AutoML 訓練影像分類模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_automl_images.ipynb)
- [瞭解如何使用 Google Cloud 管道元件，透過 Gemini Enterprise Agent Platform AutoML，使用表格資料訓練分類模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/automl_tabular_classification_beans.ipynb)
- [瞭解如何使用 Google Cloud 管道元件，透過 Gemini Enterprise Agent Platform AutoML，使用表格資料訓練線性迴歸模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_automl_tabular.ipynb)
- [瞭解如何使用 Google Cloud 管道元件，透過 Gemini Enterprise Agent Platform AutoML 訓練文字分類模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_automl_text.ipynb)
- [瞭解如何使用 Google Cloud 管道元件，上傳並部署模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_model_train_upload_deploy.ipynb)

## 版本記錄與版本說明

如要進一步瞭解 Google Cloud Pipeline Components SDK 的版本記錄與變更，請參閱 [Google Cloud Pipeline Components SDK 版本說明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

### 技術支援聯絡資訊

如有任何問題，請聯絡
[kubeflow-pipelines-components@google.com](mailto: kubeflow-pipelines-components@google.com).
