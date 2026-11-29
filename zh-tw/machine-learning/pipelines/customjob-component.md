---
title: "自訂訓練工作元件"
original_title: "Custom training job component"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/customjob-component"
lastmod: "2026-11-20T00:25:38+00:00"
---

[自訂訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)可讓您在 Gemini Enterprise Agent Platform 中執行自訂機器學習（ML）訓練程式碼。

## `CustomTrainingJobOp`

[`CustomTrainingJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.CustomTrainingJobOp) 元件提供 [`CustomJob` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs.md.txt)的完整功能，可使用 [`ContainerSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ContainerSpec.md.txt) 或 [`PythonPackageSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#PythonPackageSpec) 執行個體，進行單一或分散式訓練。

## `create_custom_training_job_from_component` 函式

[`create_custom_training_job_from_component`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component) 公用程式會將指定的容器或 Python 元件轉換為在 Gemini Enterprise Agent Platform 中執行自訂工作的元件。這可簡化自訂訓練工作的建立。所提供元件的所有輸入與輸出都會複製到建構而成的訓練工作運算子。

請注意，此公用程式會建構一個 `ClusterSpec`，其中主要工作站與所有工作站都使用相同的規格，也就是說，所有與磁碟和機器規格相關的參數都會套用到所有複本。這適用於下列使用情境，例如您使用 [`MultiWorkerMirroredStrategy`](https://www.tensorflow.org/api_docs/python/tf/distribute/experimental/MultiWorkerMirroredStrategy) 或 [`MirroredStrategy`](https://www.tensorflow.org/api_docs/python/tf/distribute/MirroredStrategy) 進行訓練。

此元件不支援 `CustomJob` Python 套件訓練，或使用不同工作站集區規格的分散式訓練。

## API 參考

- 如需元件參考，請參閱 [CustomJob 元件的 Google Cloud SDK 參考](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html)。
- 如需 Agent Platform API 參考，請參閱 [`CustomJob` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs.md.txt)頁面。

## 版本記錄與版本說明

如要進一步瞭解 Google Cloud Pipeline Components SDK 的版本記錄與變更，請參閱 [Google Cloud Pipeline Components SDK 版本說明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

## 技術支援聯絡資訊

如有任何問題，請聯絡
[kubeflow-pipelines-components@google.com](mailto: kubeflow-pipelines-components@google.com).
