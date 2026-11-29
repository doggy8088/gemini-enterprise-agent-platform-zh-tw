---
title: "預先建置的容器"
original_title: "Pre-built containers"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers"
lastmod: "2026-11-20T00:25:16+00:00"
---

Gemini Enterprise Agent Platform 提供 Docker 容器映像檔，您可以將其作為*預先建置的容器*執行，以從訓練好的模型成品提供推論與[說明](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt)。這些容器依機器學習（ML）架構與架構版本分類，提供 [HTTP 推論伺服器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#server)，讓您只需最少的設定即可提供推論。在許多情況下，使用預先建置的容器比[自行建立用於推論的自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container)更簡單。

本文件列出用於推論與說明的預先建置容器，並說明如何將其與您[使用 Agent Platform 自訂訓練功能建立的](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements)模型成品，或在 Agent Platform 之外建立的模型成品搭配使用。

## 支援政策與時程

Gemini Enterprise Agent Platform 會依據時程支援每個架構版本，以盡量減少安全性弱點。請參閱[支援政策時程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/framework-support-policy.md.txt#support_policy_schedule)，瞭解支援結束與可用性結束日期的影響。

## 可用的容器映像檔

下列每個容器映像檔都可在數個 Artifact Registry 存放區中取得，這些存放區會[將資料儲存在不同的位置](https://docs.cloud.google.com/artifact-registry/docs/repo-locations)。當您執行自訂訓練時，可以使用映像檔的任何 URI；每個 URI 提供的都是相同的容器映像檔。如果您使用 Google Cloud 控制台建立 [`Model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) 資源，Google Cloud 控制台會選取與[您使用 Agent Platform 的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)最相符的 URI，以降低延遲。

> [!NOTE]
> **注意：** 不支援使用不含 `latest` 標記的映像檔名稱。您必須使用帶有 `latest` 標記的映像檔。

### TensorFlow

#### 可用的 TensorFlow 容器映像檔（按一下展開）

| ML 架構版本 | 支援的加速器（以及適用的 CUDA 版本） | 修補程式與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| 2.15 | 僅 CPU | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-15:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-15:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-15:latest` |
| 2.15 | GPU (CUDA 12.x) | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-15:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-15:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-15:latest` |
| 2.14 | 僅 CPU | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-14:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-14:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-14:latest` |
| 2.14 | GPU (CUDA 12.x) | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-14:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-14:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-14:latest` |
| 2.13 | 僅 CPU | Nov 28, 2024 | Nov 28, 2025 |   |
| 2.13 | GPU (CUDA 12.x) | Nov 28, 2024 | Nov 28, 2025 |   |
| 2.12 | 僅 CPU | June 30, 2024 | June 30, 2025 |   |
| 2.12 | GPU (CUDA 11.x) | June 30, 2024 | June 30, 2025 |   |
| 2.11 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.11 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.7 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.7 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.6 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.6 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.5 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.5 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.4 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.4 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.3 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.3 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.2 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.2 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.1 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.1 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.15 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.15 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |

### 最佳化 TensorFlow 執行階段

下列容器映像檔使用最佳化 TensorFlow 執行階段。如需更多資訊，請參閱[使用最佳化 TensorFlow 執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime.md.txt)。

#### 可用的最佳化 TensorFlow 執行階段容器映像檔（按一下展開）

| ML 架構版本 | 支援的加速器（以及適用的 CUDA 版本） | 修補程式與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| nightly | 僅 CPU | 不適用 | 不適用 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` |
| nightly | GPU (CUDA 12.x) | 不適用 | 不適用 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` |
| nightly | Cloud TPU | 不適用 | 不適用 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` |
| 2.17 | 僅 CPU | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` |
| 2.17 | GPU (CUDA 12.x) | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` |
| 2.17 | Cloud TPU | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` |
| 2.16 | 僅 CPU | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.16 | GPU (CUDA 12.x) | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.16 | Cloud TPU | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.15 | 僅 CPU | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.15 | GPU (CUDA 12.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.15 | Cloud TPU | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.14 | 僅 CPU | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.14 | GPU (CUDA 11.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.13 | 僅 CPU | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.13 | GPU (CUDA 11.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.12 | 僅 CPU | May 15, 2024 | May 15, 2025 |   |
| 2.12 | GPU (CUDA 11.x) | May 15, 2024 | May 15, 2025 |   |
| 2.11 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.11 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |

<br />

### PyTorch

#### 可用的 PyTorch 容器映像檔（按一下展開）

| ML 架構版本 | 支援的加速器（以及適用的 CUDA 版本） | 修補程式與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| 2.4 (Python 3.9) | 僅 CPU | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-4:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-4:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-4:latest` |
| 2.4 (Python 3.9) | GPU (CUDA 12.x) | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-4:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-4:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-4:latest` |
| 2.4 (Python 3.9) | Cloud TPU | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-4:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-4:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-4:latest` |
| 2.3 (Python 3.9) | 僅 CPU | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-3:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-3:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-3:latest` |
| 2.3 (Python 3.9) | GPU (CUDA 12.x) | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-3:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-3:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-3:latest` |
| 2.3 (Python 3.9) | Cloud TPU | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-3:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-3:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-3:latest` |
| 2.2 (Python 3.9) | 僅 CPU | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-2:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-2:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-2:latest` |
| 2.2 (Python 3.9) | GPU (CUDA 12.x) | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-2:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-2:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-2:latest` |
| 2.2 (Python 3.9) | Cloud TPU | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-2:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-2:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-2:latest` |
| 2.1 (Python 3.9) | 僅 CPU | Dec 01, 2024 | Dec 01, 2025 |   |
| 2.1 (Python 3.9) | GPU (CUDA 12.x) | Dec 01, 2024 | Dec 01, 2025 |   |
| 2.1 (Python 3.9) | Cloud TPU | Dec 01, 2024 | Dec 01, 2025 |   |
| 2.0 (Python 3.9) | 僅 CPU | Jul 27, 2024 | Jul 27, 2025 |   |
| 2.0 (Python 3.9) | GPU (CUDA 11.x) | Jul 27, 2024 | Jul 27, 2025 |   |
| 1.13 (Python 3.8) | 僅 CPU | May 15, 2024 | May 15, 2025 |   |
| 1.13 (Python 3.8) | GPU (CUDA 11.x) | May 15, 2024 | May 15, 2025 |   |
| 1.12 | 僅 CPU | May 15, 2024 | May 15, 2025 |   |
| 1.12 | GPU (CUDA 11.x) | May 15, 2024 | May 15, 2025 |   |
| 1.11 | 僅 CPU | May 15, 2024 | May 15, 2025 |   |
| 1.11 | GPU (CUDA 11.x) | May 15, 2024 | May 15, 2025 |   |

### scikit-learn

#### 可用的 scikit-learn 容器映像檔（按一下展開）

| ML 架構版本 | 支援的加速器（以及適用的 CUDA 版本） | 修補程式與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| 1.6 (Python 3.10) | 僅 CPU | Oct 14, 2026 | Oct 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-6:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-6:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-6:latest` |
| 1.5 (Python 3.10) | 僅 CPU | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-5:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-5:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-5:latest` |
| 1.4 (Python 3.10) | 僅 CPU | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-4:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-4:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-4:latest` |
| 1.3 (Python 3.10) | 僅 CPU | Nov 28, 2024 | Nov 28, 2025 |   |
| 1.2 (Python 3.10) | 僅 CPU | June 30, 2024 | June 30, 2025 |   |
| 1.0 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.24 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.23 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.22 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.20 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |

### XGBoost

#### 可用的 XGBoost 容器映像檔（按一下展開）

| ML 架構版本 | 支援的加速器（以及適用的 CUDA 版本） | 修補程式與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| 2.1 (Python 3.10) | 僅 CPU | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-1:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-1:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-1:latest` |
| 2.0 (Python 3.10) | 僅 CPU | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-0:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-0:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-0:latest` |
| 1.7 (Python 3.10) | 僅 CPU | June 30, 2024 | Dec 30, 2025 |   |
| 1.6 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.5 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.4 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.3 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.2 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.1 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.90 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.82 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |

## 使用預先建置的容器

您可以在[建立自訂 `TrainingPipeline` 資源以上傳 `Model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt#custom-job-model-upload) 時，或在[將模型成品匯入為 `Model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt) 時，指定用於推論的預先建置容器。

若要使用這些預先建置的容器之一，您必須將模型儲存為一或多個符合預先建置容器要求的*模型成品*。如需更多資訊，請參閱[匯出模型成品以供推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts.md.txt)。

下列筆記本示範如何使用預先建置的容器來提供推論。

| 您想做什麼？ | 筆記本 |
|---|---|
| 使用預先建置的容器訓練並提供 TensorFlow 模型 | [自訂訓練與線上推論](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb) |
| 使用預先建置的容器提供 PyTorch 模型 | [在 Agent Platform 上使用預先建置的提供容器來提供 PyTorch 影像模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/pytorch_image_classification_with_prebuilt_serving_containers.ipynb) |
| 使用預先建置的容器部署並代管 Stable Diffusion 模型 | [在 Agent Platform 上部署並代管 Stable Diffusion 模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/torchserve/dreambooth_stablediffusion.ipynb) |

## 筆記本

> [!NOTE]
> To learn more,
> run the "Serving PyTorch image models with prebuilt containers on " notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/pytorch_image_classification_with_prebuilt_serving_containers.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fprediction%2Fpytorch_image_classification_with_prebuilt_serving_containers.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/prediction/pytorch_image_classification_with_prebuilt_serving_containers.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/pytorch_image_classification_with_prebuilt_serving_containers.ipynb)

## 後續步驟

- 瞭解如何[將模型部署到端點以提供推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api)。
