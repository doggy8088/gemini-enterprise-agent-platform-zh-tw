---
title: "訓練指南"
original_title: "Training guide"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-guide"
lastmod: "2026-11-20T00:25:16+00:00"
---

這份新手指南介紹在 Gemini Enterprise Agent Platform 上進行自訂訓練。自訂訓練是指使用 TensorFlow、PyTorch 或 XGBoost 等 ML 架構來訓練模型。

## 學習目標

**Gemini Enterprise Agent Platform 經驗程度**：新手

**預估閱讀時間**：15 分鐘

**您將學到**：

- 使用代管服務進行自訂訓練的優點。
- 打包訓練程式碼的最佳做法。
- 如何提交與監控訓練工作。

## 為什麼要使用代管訓練服務？

想像您正在處理一個新的 ML 問題。您開啟筆記本，匯入
資料，並執行實驗。在這種情境下，您使用所選的 ML
架構建立模型，並執行筆記本儲存格來執行訓練迴圈。
訓練完成後，您評估模型的結果、進行修改，
然後重新執行訓練。這個工作流程適合用於實驗，
但當您開始思考如何運用 ML 來建構正式版應用程式時，
您可能會發現手動執行筆記本的儲存格並不是
最方便的選項。

舉例來說，如果您的資料集與模型規模龐大，您可能會想嘗試
分散式訓練。此外，在正式版環境中，您不太可能
只需要訓練模型一次。隨著時間推移，您會重新訓練模型，
確保它保持最新狀態並持續產生有價值的結果。當您想
大規模自動化實驗，或為正式版
應用程式重新訓練模型時，使用代管 ML 訓練服務可以簡化您的工作流程。

本指南介紹在
Gemini Enterprise Agent Platform 上訓練自訂模型。由於訓練服務是全代管的，
Gemini Enterprise Agent Platform 會自動佈建運算資源、執行
訓練工作，並在訓練工作完成後確保刪除運算資源。請注意，這裡未涵蓋其他自訂項目、功能
以及與服務介接的方式。本
指南旨在提供概覽。詳情請參閱
[Gemini Enterprise Agent Platform 訓練文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)。

## 自訂訓練概覽

在 Gemini Enterprise Agent Platform 上訓練自訂模型遵循下列標準工作流程：

1. 打包您的訓練應用程式程式碼。

2. 設定並提交自訂訓練工作。

3. 監控自訂訓練工作。

## 打包訓練應用程式程式碼

在 Gemini Enterprise Agent Platform 上執行自訂訓練工作是透過容器來完成。
容器是應用程式程式碼的封裝，在此是指您的訓練
程式碼，連同執行程式碼所需的相依性，例如特定版本的程式庫。
除了有助於管理相依性之外，
容器幾乎可以在任何地方執行，因此可攜性更高。將訓練程式碼連同其參數與相依性
打包到容器中，以建立可攜式元件，是將
ML 應用程式從原型推向正式版的重要步驟。

開始自訂訓練工作之前，您需要打包
訓練應用程式。在此，訓練應用程式是指一個或
多個檔案，負責執行載入資料、預先處理資料、
定義模型，以及執行訓練迴圈等工作。Gemini Enterprise Agent Platform
訓練服務會執行您提供的任何程式碼，因此訓練應用程式中
包含哪些步驟完全由您決定。

Gemini Enterprise Agent Platform 提供
[預先建置的容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)
，適用於 TensorFlow、PyTorch、XGBoost 和 Scikit-learn。這些容器會
定期更新，並包含訓練程式碼中可能需要的常用程式庫。您可以選擇使用其中一個
容器來執行訓練程式碼，或建立自訂容器，預先安裝訓練程式碼與
相依性。

在 Gemini Enterprise Agent Platform 上打包程式碼有三種選項：

1. 提交單一 Python 檔案。
2. 建立 Python 原始碼發行版。
3. 使用自訂容器。

### Python 檔案

這個選項適合用於快速實驗。如果執行訓練應用程式所需的所有程式碼都在一個 Python
檔案中，且其中一個預先建置的 Gemini Enterprise Agent Platform 訓練容器具備執行應用程式所需的
所有程式庫，就可以使用這個選項。如需將訓練應用程式打包為單一 Python 檔案的範例，請參閱筆記本教學課程
[自訂訓練與批次推論](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-batch.ipynb)。

### Python 原始碼發行版

您可以建立
[Python 原始碼發行版](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt#create-source-distribution)
，其中包含您的訓練應用程式。您會將原始碼發行版
連同訓練程式碼與相依性儲存在 Cloud Storage 值區中。如需
將訓練應用程式打包為 Python 原始碼發行版的範例，
請參閱筆記本教學課程[訓練、調校與部署 PyTorch 分類模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/pytorch-text-sentiment-classification-custom-train-deploy.ipynb)。

### 自訂容器

當您想進一步掌控應用程式時，
或想執行非 Python 撰寫的程式碼時，這個選項很有用。在這種情況下，您需要
撰寫 Dockerfile、建置自訂映像檔，並將其推送至 Artifact Registry。
如需將訓練應用程式容器化的範例，請參閱筆記本
教學課程[使用 Profiler 分析模型訓練效能](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/custom_training_tensorboard_profiler.ipynb)。

### 建議的訓練應用程式結構

如果您選擇將程式碼打包為 Python 原始碼發行版或
自訂容器，建議您依下列方式組織應用程式：

    training-application-dir/
    ....setup.py
    ....Dockerfile
    ....trainer/
    ........task.py
    ........model.py
    ........utils.py

請建立目錄來存放所有訓練應用程式程式碼，在此
範例中為 `training-application-dir`。如果您使用 Python 原始碼發行版，此目錄會包含 `setup.py` 檔案；
如果您使用自訂容器，則會包含 `Dockerfile`。

在兩種情境中，這個高階目錄還會包含子目錄
`trainer`，其中包含執行訓練的所有程式碼。在 `trainer` 中，
`task.py` 是應用程式的主要進入點。這個檔案會執行模型
訓練。您可以選擇將所有程式碼都放在這個檔案中，但對於
正式版應用程式，您可能會需要其他檔案，例如
`model.py`、`data.py`、`utils.py` 等。

## 執行自訂訓練

Gemini Enterprise Agent Platform 上的訓練工作會自動佈建運算資源、
執行訓練應用程式程式碼，並在訓練工作完成後確保刪除運算資源。

當您建構更複雜的工作流程時，很可能會使用
[Agent Platform Python SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt) 來
設定、提交與監控訓練工作。不過，第一次執行自訂訓練工作時，
使用 Google Cloud 控制台可能會比較容易。

1. 在 Google Cloud 控制台中，前往「Training」頁面。

   [前往 Training](https://console.cloud.google.com/agent-platform/training/training-pipelines)
2. 按一下「Train new model」。

3. 在模型「Training method」下方，選取「Custom training (advanced)」。

   ![指定訓練方法](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/start/images/custom_training/custom_training_method.png)
4. 在 Training Container 區段中，根據打包應用程式的方式，選取預先建置或自訂容器。

   ![指定訓練容器](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/start/images/custom_training/choose_container.png)
5. 在「Compute and pricing」下方，指定訓練工作的硬體。對於單一節點訓練，您只需要設定 Worker Pool 0。如果您有興趣執行分散式訓練，則需要瞭解其他工作站集區，詳情請參閱[分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)。

   ![訓練運算](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/start/images/custom_training/training_compute.png)

設定推論容器是選用的。如果您只想在
Gemini Enterprise Agent Platform 上訓練模型並存取產生的已儲存模型構件，
可以略過這個步驟。如果您想在 Gemini Enterprise Agent Platform 代管推論服務上代管並部署產生的模型，就需要設定
推論容器。詳情請參閱
[從自訂訓練模型取得推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions.md.txt)。

## 監控訓練工作

您可以在 Google Cloud 控制台中監控訓練工作。您會看到已執行所有工作的清單。
您可以點按特定工作，並在發生問題時檢查
記錄。

![訓練資訊主頁](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/start/images/custom_training/monitor_training.png)

## 筆記本

> [!NOTE]
> 如要查看為自訂訓練工作啟用 Profiler 的範例，
> 請在您選擇的環境中執行下列筆記本：
>
> - "Training, tuning and deploying a PyTorch text sentiment classification model on ":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/pytorch-text-sentiment-classification-custom-train-deploy.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftraining%2Fpytorch-text-sentiment-classification-custom-train-deploy.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/training/pytorch-text-sentiment-classification-custom-train-deploy.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/pytorch-text-sentiment-classification-custom-train-deploy.ipynb)
> - "Get started with Distributed Training":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/get_started_with_vertex_distributed_training.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftraining%2Fget_started_with_vertex_distributed_training.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/training/get_started_with_vertex_distributed_training.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/get_started_with_vertex_distributed_training.ipynb)
> - "Run hyperparameter tuning for a TensorFlow model":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/hyperparameter_tuning_tensorflow.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftraining%2Fhyperparameter_tuning_tensorflow.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/training/hyperparameter_tuning_tensorflow.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/hyperparameter_tuning_tensorflow.ipynb)
> - " TensorBoard custom training with prebuilt container":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_prebuilt_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_custom_training_with_prebuilt_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_custom_training_with_prebuilt_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_prebuilt_container.ipynb)
> - "PyTorch distributed training with Reduction Server":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/reduction_server/pytorch_distributed_training_reduction_server.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Freduction_server%2Fpytorch_distributed_training_reduction_server.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/reduction_server/pytorch_distributed_training_reduction_server.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/reduction_server/pytorch_distributed_training_reduction_server.ipynb)
> - "Custom training and batch prediction (image classification)":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-batch.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-batch.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/custom/sdk-custom-image-classification-batch.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-batch.ipynb)
> - "Custom training and online prediction (image classification)":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-online.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)

## 影片

- [訓練自訂模型](https://www.youtube.com/watch?v=VRQXIiNLdAk)
