---
title: "介面"
original_title: "Interfaces"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/interfaces"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> 如要進一步瞭解，
> 請在下列其中一個環境中執行「Learn how to build Python function-based Kubeflow pipeline
> components」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/lightweight_functions_component_io_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Flightweight_functions_component_io_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/pipelines/lightweight_functions_component_io_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/lightweight_functions_component_io_kfp.ipynb)

本頁列出可用來在 Agent Platform Pipelines 上定義及執行 ML 管線的介面。

## 用來定義管線的介面

Agent Platform Pipelines 支援使用 Kubeflow Pipelines (KFP) SDK 或 TensorFlow Extended (TFX) SDK 定義的 ML 管線。

### Kubeflow Pipelines (KFP) SDK

![Kubeflow Pipelines logo](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/icons/kfp_logo.png)

如果您的使用情境不需要使用 TensorFlow Extended 來處理大量結構化或文字資料，請一律使用 KFP。Agent Platform Pipelines 支援 KFP SDK v2.0 或更新版本。

使用 KFP SDK 時，您可以建構自訂元件來定義 ML 工作流程，也可以重複使用預先建構的元件，例如 Google Cloud Pipeline Components。Google Cloud Pipeline Components 可讓您在 ML 管線中輕鬆使用 Gemini Enterprise 服務（例如 AutoML）。Agent Platform Pipelines 支援 Google Cloud Pipeline Components SDK v2 或更新版本。如要進一步瞭解 Google Cloud Pipeline Components，請參閱
[Google Cloud Pipeline Components 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt)。

如要瞭解如何使用 Kubeflow Pipelines 建構管線，請參閱
[建構管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。如要進一步瞭解 Kubeflow Pipelines，請參閱 [Kubeflow Pipelines 文件](https://www.kubeflow.org/docs/components/pipelines/)。

### TensorFlow Extended (TFX) SDK

![TFX SDK logo](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/icons/tfx_icon.png)

如果您在 ML 工作流程中使用 TensorFlow Extended 來處理數 TB 的結構化或文字資料，請使用 TFX。Agent Platform Pipelines 支援 TFX SDK v0.30.0 或更新版本。

如要瞭解如何使用 TFX 建構 ML 管線，請參閱
[開始使用教學課程](https://www.tensorflow.org/tfx/tutorials)一節，見 [TensorFlow Extended 正式環境教學課程](https://www.tensorflow.org/tfx/tutorials#tfx-on-google-cloud)。

## 用來執行管線的介面

定義 ML 管線後，您可以使用下列任一介面建立 ML 管線執行：

- REST API

- SDK 用戶端

- Google Cloud console

> [!NOTE]
> **注意事項：**Agent Platform Pipelines 不支援 gcloud CLI 介面。

如要進一步瞭解可用來與 Gemini Enterprise API 互動的介面，請參閱[Gemini Enterprise API 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-interfaces.md.txt)。

### REST API

如要使用 REST 建立管線執行，請使用 `Pipelines` 服務 API。這個 API 使用 [`projects.locations.pipelineJobs`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs.md.txt) REST 資源。

> [!NOTE]
> **注意事項：**對 `Pipelines` 服務 API 的重大變更會以預覽發布的方式公告。您可以測試預覽公告中提到的變更，請參閱 [`projects.locations.pipelineJobs` (v1beta1)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs.md.txt) 的 API 文件。如要進一步瞭解預覽發布階段，請參閱[發布階段說明](https://cloud.google.com/products#product-launch-stages)。

### SDK 用戶端

Agent Platform Pipelines 可讓您使用 Vertex AI SDK for Python 或用戶端程式庫建立管線執行。

#### Agent Platform SDK for Python

Vertex AI SDK for Python（`aiplatform`）是透過程式使用 `Pipelines` 服務 API 的建議 SDK。如要進一步瞭解這個 SDK，請參閱 [`google.cloud.aiplatform.PipelineJob` 的 API 文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform/google.cloud.aiplatform.PipelineJob)。

#### 用戶端程式庫

用戶端程式庫是以程式產生的 API 用戶端（GAPIC）SDK。Agent Platform Pipelines 支援下列用戶端程式庫：

- Python（`aiplatform` `v1` 和 `v1beta1`）

- Java

- Node.js

- [Go](https://cloud.google.com/go/docs/reference/cloud.google.com/go/aiplatform/latest/apiv1#cloud_google_com_go_aiplatform_apiv1_PipelineClient)

如要進一步瞭解，請參閱[安裝 Gemini Enterprise Agent Platform 用戶端程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries.md.txt)。

### Google Cloud console（GUI）

Google Cloud console 是檢視及監控管線執行的建議方式。您也可以使用 Google Cloud console 執行其他工作，例如建立、刪除及複製管線執行、存取範本庫，以及擷取管線執行的計費標籤。

[前往 Google Cloud console 的「管線」](https://console.cloud.google.com/agent-platform/pipelines)

## 後續步驟

- 首先[瞭解如何使用 Kubeflow Pipelines SDK 定義管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。

- [瞭解如何執行管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)。

- 瞭解[在 Gemini Enterprise Agent Platform 上實作自訂訓練 ML 模型的最佳做法](https://cloud.google.com/architecture/ml-on-gcp-best-practices#machine-learning-workflow-orchestration)。
