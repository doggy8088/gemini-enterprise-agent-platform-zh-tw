---
title: "TensorFlow"
original_title: "TensorFlow"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/tensorflow"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁說明 Gemini Enterprise Agent Platform 的 TensorFlow 整合，並提供資源，展示如何在 Gemini Enterprise Agent Platform 上使用 TensorFlow。Gemini Enterprise Agent Platform 的 TensorFlow 整合可讓您更輕鬆地在正式環境中訓練、部署及編排 TensorFlow 模型。

## 在筆記本中執行程式碼

Agent Platform 提供兩種在筆記本中執行程式碼的選項：Colab Enterprise 與 Gemini Enterprise Agent Platform Workbench。如需進一步瞭解這些選項，請參閱
[選擇筆記本解決方案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/notebook-solution.md.txt)。

## 用於訓練的預先建置容器

Gemini Enterprise Agent Platform 提供用於模型訓練的預先建置 Docker 容器映像檔。這些容器按機器學習框架與框架版本整理，並包含您在訓練程式碼中可能想使用的常見相依性。

如要瞭解哪些 TensorFlow 版本有預先建置的訓練容器，以及如何使用預先建置的訓練容器訓練模型，請參閱 [Prebuilt containers for
custom training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers#tensorflow)。

## 分散式訓練

您可以在 Gemini Enterprise Agent Platform 上執行 TensorFlow 模型的分散式訓練。對於多工作站訓練，您可以使用 Reduction Server 進一步最佳化 all-reduce 集合運算的效能。如需進一步瞭解 Gemini Enterprise Agent Platform 上的分散式訓練，請參閱
[Distributed training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)。

## 用於推論的預先建置容器

與用於訓練的預先建置容器類似，Gemini Enterprise Agent Platform 提供預先建置的容器映像檔，可用於提供 TensorFlow 模型的推論與解釋，無論模型是在 Gemini Enterprise Agent Platform 內建立或在外部建立。這些映像檔提供 HTTP 推論伺服器，讓您以最少的設定提供推論服務。

如要瞭解哪些 TensorFlow 版本有預先建置的訓練容器，以及如何使用預先建置的訓練容器訓練模型，請參閱 [Prebuilt containers for
custom training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers#tensorflow)。

### 最佳化的 TensorFlow 執行階段

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

[最佳化的 TensorFlow 執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime)使用模型最佳化與新的 Google 專有技術，與 Gemini Enterprise Agent Platform 用於 TensorFlow 的標準預先建置推論容器相比，可提高推論速度並降低成本。

## TensorFlow Cloud Profiler 整合

使用 Gemini Enterprise Agent Platform 的 TensorFlow Cloud Profiler 整合，監控並最佳化訓練工作的效能，以更便宜、更快速地訓練模型。TensorFlow Cloud Profiler 可協助您瞭解訓練運算的資源消耗，以便找出並消除效能瓶頸。

如需進一步瞭解 Agent Platform TensorFlow Cloud Profiler，請參閱 [Profile model training performance
using Profiler](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler)。

## 在 Gemini Enterprise Agent Platform 上使用 TensorFlow 的資源

如要進一步瞭解並開始在 Gemini Enterprise Agent Platform 中使用 TensorFlow，請參閱下列資源。

- [Prototype to
  Production](https://www.youtube.com/playlist?list=PLIivdWyY5sqJAyUJbbsc8ZyGLNT4isnuB)：
  提供和端對端範例的影片系列，展示如何在 Gemini Enterprise Agent Platform 上開發與部署自訂 TensorFlow 模型。

- [Optimize training performance with Reduction Server on
  Gemini Enterprise Agent Platform](https://cloud.google.com/blog/topics/developers-practitioners/optimize-training-performance-reduction-server-vertex-ai)：
  一篇部落格文章，說明如何透過使用 Reduction Server 最佳化 Gemini Enterprise Agent Platform 上的分散式訓練。

- [How to optimize training performance with the
  TensorFlow Cloud Profiler on
  Gemini Enterprise Agent Platform](https://cloud.google.com/blog/topics/developers-practitioners/how-optimize-training-performance-tensorflow-profiler-vertex-ai)：
  一篇部落格文章，說明如何使用 Gemini Enterprise Agent Platform TensorFlow Cloud Profiler 找出訓練工作中的效能瓶頸。

- [Custom model batch prediction with feature
  filtering](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/custom_batch_prediction_feature_filter.ipynb)：
  一個筆記本教學課程，說明如何使用 Agent Platform SDK for Python 訓練自訂表格分類模型，並使用特徵篩選執行批次推論。

- [Agent Platform Pipelines: Custom training with prebuilt Google Cloud
  Pipeline Components](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb)：
  一個筆記本教學課程，說明如何使用 Gemini Enterprise Agent Platform Pipelines 搭配預先建置的 Google Cloud Pipeline Components 進行自訂訓練。

- [Co-host TensorFlow models on the same VM for
  predictions](https://codelabs.developers.google.com/vertex-cohost-prediction#0)：
  一個 Codelab，說明如何使用 Gemini Enterprise Agent Platform 中的共同代管模型功能，在同一部 VM 上代管多個模型以進行線上推論。
