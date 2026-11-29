---
title: "訓練自訂圖片分類模型"
original_title: "Training"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/training"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
> 如要進一步瞭解，
> 請在您選擇的環境中執行下列筆記本：
>
> - 「使用 the for Python 來訓練並部署自訂圖片分類模型以進行批次預測。」：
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
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
>   Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/custom/sdk-custom-image-classification-batch.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-batch.ipynb)
> - 「使用 the for Python 來訓練並部署自訂圖片分類模型以進行線上預測。」：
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
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
>   Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)

本頁說明如何在 Agent Platform 上執行 TensorFlow Keras 訓練應用程式。這個模型會訓練一個圖片分類模型，可依花卉類型分類花卉。
本教學課程包含以下幾個頁面：

<br />

1. [設定專案與環境。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom.md.txt)

2. 訓練自訂圖片分類模型。

3. [透過自訂圖片分類模型提供預測。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/serving)

4. [清理專案。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup.md.txt)

本教學課程的每一頁都假設您已完成前面幾頁的指示。
本文件的其餘部分假設您使用的是在學習[本教學課程的第一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom)時建立的 Cloud Shell 環境。如果您原本的 Cloud Shell 工作階段已關閉，可以依照下列步驟回到該環境：

<br />

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [Activate Cloud Shell](https://console.cloud.google.com/?cloudshell=true)
2. 在 Cloud Shell 工作階段中，執行下列指令：

   ```bash
   cd hello-custom-sample
   ```

## 執行自訂訓練管線

本節說明如何使用您上傳至 Cloud Storage 的訓練套件，執行 Agent Platform 自訂訓練管線。

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往
   **Training pipelines** 頁面。

   [前往 Training pipelines](https://console.cloud.google.com/agent-platform/training/training-pipelines)
2. 按一下 **Create**，開啟 **Train new model** 窗格。

3. 在 **Choose training method** 步驟中，執行下列操作：

   1. 在 **Dataset** 下拉式清單中，選取 **No managed dataset** 。這個訓練應用程式會從 [TensorFlow
      Datasets](https://www.tensorflow.org/datasets/) 程式庫載入資料，而不是使用受管理的 Agent Platform
      資料集。

   2. 確認已選取 **Custom training (advanced)**。

   按一下 **Continue**。
4. 在 **Model details** 步驟的 **Name** 欄位中，輸入
   `hello_custom`。按一下 **Continue**。

5. 在 **Training container** 步驟中，提供 Agent Platform 使用您上傳至
   Cloud Storage 的訓練套件所需的資訊：

   1. 選取 **Prebuilt container**。

   2. 在 **Model framework** 下拉式清單中，選取 **TensorFlow**。

   3. 在 **Model framework version** 下拉式清單中，選取 **2.3**。

   4. 在 **Package location** 欄位中，輸入
      `cloud-samples-data/ai-platform/hello-custom/hello-custom-sample-v1.tar.gz`。

   5. 在 **Python module** 欄位中，輸入 `trainer.task`。`trainer` 是
      tarball 中 Python 套件的名稱，`task.py` 包含您的訓練程式碼。因此，`trainer.task` 是您希望 Agent Platform 執行的模組名稱。

   6. 在 **Model output directory** 欄位中，按一下 **Browse** 。在
      **Select folder** 窗格中執行下列操作：

      1. 前往您的 Cloud Storage 值區。

      2. 按一下 **Create new folder**。

      3. 將新資料夾命名為 `output`，然後按一下 **Create**。

      4. 按一下 **Select**。

      確認該欄位的值為
      `gs://BUCKET_NAME/output`，其中 <var translate="no">BUCKET_NAME</var>
      是您的 Cloud Storage 值區名稱。

      這個值會透過
      [`baseOutputDirectory` API
      欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#FIELDS.base_output_directory)傳遞給 Agent Platform，該欄位會設定
      訓練應用程式在執行時可以存取的數個環境變數。

      例如，將這個欄位設為
      `gs://BUCKET_NAME/output` 時，Agent Platform 會將
      `AIP_MODEL_DIR` 環境變數設為
      `gs://BUCKET_NAME/output/model`。訓練結束時，
      Agent Platform 會使用 `AIP_MODEL_DIR` 目錄中的構件
      建立模型資源。

      進一步瞭解[這個欄位設定的環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#environment-variables)。

   按一下 **Continue**。
6. 在選用的 **Hyperparameters** 步驟中，確認已清除 **Enable
   hyperparameter tuning** 核取方塊。本教學課程不使用超參數微調。按一下 **Continue**。

7. 在 **Compute and pricing** 步驟中，為自訂訓練工作配置資源：

   1. 在 **Region** 下拉式清單中，選取 **us-central1 (Iowa)**。

   2. 在 **Machine type** 下拉式清單中，從
      **Standard** 專區選取 **n1-standard-4**。

   請勿為本教學課程新增任何加速器或工作站集區。按一下
   **Continue**。
8. 在 **Prediction container** 步驟中，提供 Agent Platform 提供預測
   所需的資訊：

   1. 選取 **Prebuilt container**。

   2. 在 **Prebuilt container settings** 專區中，執行下列操作：

      1. 在 **Model framework** 下拉式清單中，選取 **TensorFlow**。

      2. 在 **Model framework version** 下拉式清單中，選取 **2.3**。

      3. 在 **Accelerator type** 下拉式清單中，選取 **None**。

      4. 確認 **Model directory** 欄位的值為
         `gs://BUCKET_NAME/output`，其中
         <var translate="no">BUCKET_NAME</var> 是您的 Cloud Storage
         值區名稱。這與您在先前步驟中提供的 **Model output directory** 值相符。

   3. 將 **Predict schemata** 專區中的欄位留空。

9. 按一下 **Start training**，開始自訂訓練管線。

您現在可以在 **Training** 頁面上查看新的*訓練管線* ，其名稱為 `hello_custom`。（您可能需要重新整理頁面。）訓練管線會執行以下兩項主要工作：

1. 訓練管線會建立名為
   `hello_custom-custom-job` 的*自訂工作*資源。稍候片刻，您可以在 **Training** 專區的 **Custom jobs** 頁面上查看這個資源：

   [前往 Custom jobs](https://console.cloud.google.com/agent-platform/training/custom-jobs)

   自訂工作會使用您在本節中指定的運算資源來執行訓練應用程式。
2. 自訂工作完成後，訓練管線會找出訓練應用程式在 Cloud Storage 值區的 `output/model/` 目錄中建立的構件，並使用這些構件建立*模型*資源。

### 監控訓練

若要查看訓練記錄，請執行下列操作：

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往
   **Custom jobs** 頁面。

   [前往 Custom jobs](https://console.cloud.google.com/agent-platform/training/custom-jobs)
2. 若要查看您剛建立的 `CustomJob` 詳細資料，請在清單中按一下
   `hello_custom-custom-job`。

3. 在工作詳細資料頁面上，按一下 **View logs**。

### 查看訓練好的模型

自訂訓練管線完成後，您可以在 Google Cloud 控制台的 Agent Platform 專區中，於
**Models** 頁面上找到訓練好的模型。

[前往 Models](https://console.cloud.google.com/agent-platform/models)

模型的名稱為 `hello_custom`。

## 後續步驟

請前往[本教學課程的下一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/serving.md.txt)，透過訓練好的 ML 模型提供預測。
