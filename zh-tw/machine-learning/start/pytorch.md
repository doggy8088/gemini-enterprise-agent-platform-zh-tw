---
title: "PyTorch"
original_title: "PyTorch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/pytorch"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!NOTE]
> 如要查看 PyTorch 整合的範例，請在下列其中一個環境中執行「Training, tuning and deploying a PyTorch text sentiment classification model」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/pytorch-text-sentiment-classification-custom-train-deploy.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftraining%2Fpytorch-text-sentiment-classification-custom-train-deploy.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/training/pytorch-text-sentiment-classification-custom-train-deploy.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/pytorch-text-sentiment-classification-custom-train-deploy.ipynb)

[Video](https://www.youtube.com/watch?v=0R6O7o6Hluw)

本頁說明 Gemini Enterprise Agent Platform 的 PyTorch 整合，並提供資源，展示如何在 Gemini Enterprise Agent Platform 上使用 PyTorch。Gemini Enterprise Agent Platform 的 PyTorch 整合可讓您更輕鬆地在正式環境中訓練、部署及編排 PyTorch 模型。

## 在筆記本中執行程式碼

Agent Platform 提供兩種在筆記本中執行程式碼的選項：Colab Enterprise 與 Gemini Enterprise Agent Platform Workbench。如需進一步瞭解這些選項，請參閱
[選擇筆記本解決方案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/notebook-solution.md.txt)。

## 用於訓練的預先建置容器

Gemini Enterprise Agent Platform 提供用於模型訓練的預先建置 Docker 容器映像檔。這些容器按機器學習框架與框架版本整理，並包含您在訓練程式碼中可能想使用的常見相依性。如要瞭解哪些 PyTorch 版本有預先建置的訓練容器，以及如何使用預先建置的訓練容器訓練模型，請參閱
[Prebuilt containers for custom training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt#pytorch)。

## 用於提供推論的預先建置容器

Gemini Enterprise Agent Platform 提供預先建置的 Docker 容器映像檔，可用於提供批次推論與線上推論。
這些容器按機器學習框架與框架版本整理，並包含您在推論程式碼中可能想使用的常見相依性。如要瞭解哪些 PyTorch 版本有預先建置的推論容器，以及如何使用預先建置的推論容器提供模型服務，請參閱
[Prebuilt containers for custom training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)。

## 分散式訓練

您可以在 Gemini Enterprise Agent Platform 上執行 PyTorch 模型的分散式訓練。對於多工作站訓練，您可以使用 Reduction Server 進一步最佳化 all-reduce 集合運算的效能。如需進一步瞭解 Gemini Enterprise Agent Platform 上的分散式訓練，請參閱
[Distributed training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)。

## 在 Gemini Enterprise Agent Platform 上使用 PyTorch 的資源

如要進一步瞭解並開始在 Gemini Enterprise Agent Platform 中使用 PyTorch，請參閱下列資源：

- [How to train and tune PyTorch models on Gemini Enterprise Agent Platform](https://cloud.google.com/blog/topics/developers-practitioners/pytorch-google-cloud-how-train-and-tune-pytorch-models-vertex-ai)：瞭解如何使用 [Gemini Enterprise Agent Platform Training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt) 透過 PyTorch 建置並訓練情感文字分類模型，以及使用 [Gemini Enterprise Agent Platform Hyperparameter Tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt) 調整 PyTorch 模型的超參數。
- [How to deploy PyTorch models on Gemini Enterprise Agent Platform](https://cloud.google.com/blog/topics/developers-practitioners/pytorch-google-cloud-how-deploy-pytorch-models-vertex-ai)：逐步說明如何使用 [TorchServe](https://pytorch.org/serve/) 作為自訂容器來部署 Pytorch 模型，方法是將模型成品部署至 [Vertex AI Inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions.md.txt) 服務。
- [Orchestrating PyTorch ML Workflows on Agent Platform Pipelines](https://cloud.google.com/blog/topics/developers-practitioners/orchestrating-pytorch-ml-workflows-vertex-ai-pipelines)：瞭解如何在 Google Cloud Gemini Enterprise Agent Platform 上使用 [Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt) 建置與編排用於訓練及部署 PyTorch 模型的 ML 管線。
- [Scalable ML Workflows using PyTorch on Kubeflow Pipelines and Vertex Pipelines](https://cloud.google.com/blog/topics/developers-practitioners/scalable-ml-workflows-using-pytorch-kubeflow-pipelines-and-vertex-pipelines)：查看以 [PyTorch](https://pytorch.org/) 為基礎的 ML 工作流程範例，這些工作流程使用 OSS [Kubeflow Pipelines](https://www.kubeflow.org/docs/components/pipelines/)（Kubeflow 專案的一部分）與 [Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)。我們會分享新增至 Kubeflow Pipelines 的 [new PyTorch built-in components](https://github.com/kubeflow/pipelines/tree/master/components/PyTorch/pytorch-kfp-components)。
- [Serving PyTorch image models with prebuilt containers on
  Agent Platform](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/pytorch_image_classification_with_prebuilt_serving_containers.ipynb)：這本筆記本會使用預先建置的 PyTorch 服務映像檔，在 Agent Platform 上部署 PyTorch 影像分類模型。

## 後續步驟

- 教學課程：使用 Google Cloud console，在 Gemini Enterprise Agent Platform 的其中一個預先建置容器環境中，使用 Gemini Enterprise Agent Platform 訓練 PyTorch 影像分類模型。

  *** ** * ** ***

  如要在 Google Cloud console 中直接依照逐步指引完成這項工作，請按一下 **Guide me**：

  [Guide me](https://console.cloud.google.com/?walkthrough_id=vertex-pytorch-custom-training)

  *** ** * ** ***
