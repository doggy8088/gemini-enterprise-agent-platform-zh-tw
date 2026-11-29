---
title: "使用超參數調校"
original_title: "Using hyperparameter tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
> 如要查看如何在 中使用超參數調校的範例，請在下列其中一個環境中執行「為 TensorFlow 模型執行超參數調校」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/hyperparameter_tuning_tensorflow.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftraining%2Fhyperparameter_tuning_tensorflow.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/training/hyperparameter_tuning_tensorflow.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/hyperparameter_tuning_tensorflow.ipynb)

超參數是控制模型訓練流程的變數，例如批次大小或深度神經網路中的隱藏層數量。超參數調校會在一系列試驗中，透過最佳化指標值來搜尋超參數值的最佳組合。指標是您加入訓練器的純量摘要，例如模型準確度。

[進一步瞭解 Gemini Enterprise Agent Platform 上的超參數調校](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview)。如需逐步範例，請參閱 [Agent Platform：超參數調校 codelab](https://codelabs.developers.google.com/vertex_hyperparameter_tuning#0)。

本頁說明如何：

- 準備您的訓練應用程式以進行超參數調校，方法是將其更新為[接受超參數做為指令列引數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning#command-line-arguments)，並[向 Agent Platform 回報指標值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning#report-metrics)。

- [建立您的超參數訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#create)。如需更多設定選項資訊，請參閱[瞭解超參數調校設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning#configuration)。

## 準備您的訓練應用程式

在超參數調校工作中，Agent Platform 會使用不同的超參數組合建立訓練工作的試驗，並使用您指定的指標評估試驗的效果。Agent Platform 會將超參數值以指令列引數的形式傳遞給您的訓練應用程式。為了讓 Agent Platform 評估試驗的效果，您的訓練應用程式必須向 Agent Platform 回報指標。

下列各節說明：

- Agent Platform 如何將超參數傳遞給您的訓練應用程式。
- 將指標從訓練應用程式傳遞給 Agent Platform 的選項。

如要進一步瞭解在 Gemini Enterprise Agent Platform 上執行的無伺服器訓練應用程式的需求，請參閱[訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt)。

### 處理要調校的超參數的指令列引數

Agent Platform 呼叫您的訓練應用程式時會設定指令列引數。請在程式碼中使用這些指令列引數：

1. 為每個超參數引數定義名稱，並使用您偏好的任何引數剖析器（例如 [`argparse`](https://docs.python.org/3/library/argparse.html)）進行剖析。設定超參數訓練工作時，請使用相同的引數名稱。

   例如，如果您的訓練應用程式是名為 `my_trainer` 的 Python 模組，而您要調校名為 `learning_rate` 的超參數，Agent Platform 會使用類似下列的指令啟動每次試驗：

   ```
   python3 -m my_trainer --learning_rate learning-rate-in-this-trial
   ```

   Agent Platform 會決定 <var translate="no">learning-rate-in-this-trial</var> 的值，並使用 `learning_rate` 引數傳入。
2. 將指令列引數的值指派給訓練程式碼中的超參數。

[進一步瞭解剖析指令列引數的需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#command-line-arguments)。

### 向 Agent Platform 回報指標

如要向 Agent Platform 回報指標，請使用 [`cloudml-hypertune` Python 套件](https://github.com/GoogleCloudPlatform/cloudml-hypertune)。這個程式庫提供向 Agent Platform 回報指標的輔助函式。

[進一步瞭解如何回報超參數指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#hp-tuning-metric)。

## 建立超參數調校工作

視您要用來建立 `HyperparameterTuningJob` 的工具而定，請選取下列其中一個分頁：

### Console

在 Google Cloud 控制台中，您無法直接建立 `HyperparameterTuningJob` 資源。不過，您可以建立會建立 `HyperparameterTuningJob` 的 `TrainingPipeline` 資源。

下列操作說明說明如何建立會建立 `HyperparameterTuningJob` 且不執行其他任何動作的 `TrainingPipeline`。如果您想使用其他 `TrainingPipeline` 功能，例如使用受管理資料集進行訓練，請參閱[建立訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)。

1. 在 Google Cloud 控制台中，前往 Agent Platform 部分的 **Training pipelines** 頁面。

   [前往 Training pipelines](https://console.cloud.google.com/agent-platform/training/training-pipelines)
2. 按一下 **Create**，開啟 **Train new model** 窗格。

3. 在 **Training method** 步驟中，指定下列設定：

   1. 在 **Dataset** 下拉式清單中，選取 **No managed dataset**。

   2. 選取 **Custom training (advanced)**。

   按一下 **Continue**。
4. 在 **Model details** 步驟中，選擇 **Train new model** 或 **Train new version**。如果您選擇訓練新模型，請輸入您選擇的名稱 <var translate="no">MODEL_NAME</var> 做為模型名稱。按一下 **Continue**。

5. 在 **Training container** 步驟中，指定下列設定：

   1. 選取訓練要使用 [**Prebuilt container** 還是 **Custom container**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods#pre-built-custom)。

   2. 視您的選擇而定，請執行下列其中一項操作：

      - 如果您想使用預先建置容器進行訓練，請提供 Agent Platform 使用您已上傳至 Cloud Storage 的訓練套件所需的資訊：

        1. 使用 **Model framework** 與 **Model framework version** 下拉式清單，指定您要使用的[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)。

        2. 在 **Package location** 欄位中，指定[您已建立並上傳的 Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container) 的 Cloud Storage URI。這個檔案通常以 `.tar.gz` 結尾。

        3. 在 **Python module** 欄位中，輸入[訓練應用程式進入點的模組名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container#python-modules)。

      - 如果您想使用[自訂容器進行訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)，請在 **Container image** 欄位中指定容器映像檔的 Artifact Registry 或 Docker Hub URI。

   3. 在 **Model output directory** 欄位中，您可以指定您有存取權的值區中某個目錄的 Cloud Storage URI。這個目錄不一定要事先存在。

      這個值會透過 [`baseOutputDirectory` API 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#FIELDS.base_output_directory)傳遞給 Agent Platform，該欄位會設定[訓練應用程式執行時可以存取的數個環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#environment-variables)。

      <br />

   4. **選用**：在 **Arguments** 欄位中，您可以指定 Agent Platform 開始執行訓練程式碼時要使用的引數。所有引數合併後的長度上限為 100,000 個字元。這些引數的行為視您使用的容器類型而定：

      - 如果您使用預先建置容器，Agent Platform 會將引數做為指令列旗標傳遞給您的 **Python module**。

      - 如果您使用自訂容器，Agent Platform 會[以這些引數覆寫容器的 `CMD` 指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings#configure)。

   按一下 **Continue**。
6. 在 **Hyperparameter tuning** 步驟中，選取 **Enable hyperparameter tuning** 核取方塊，並指定下列設定：

   1. 在 **New Hyperparameter** 部分中，指定要調校的超參數的 **Parameter name** 與 **Type**。視您指定的類型而定，請設定隨之出現的其他超參數設定。

      進一步瞭解[超參數類型及其設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview#hyperparameters)。
   2. 如果您想調校多個超參數，請按一下 **Add new parameter**，並在出現的新部分中重複上一步。

      請為每個想調校的超參數重複此步驟。
   3. 在 **Metric to optimize** 欄位與 **Goal** 下拉式清單中，指定您想[最佳化的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview#what_hyperparameter_tuning_optimizes)的名稱與目標。

   4. 在 **Maximum number of trials** 欄位中，指定您想讓 Agent Platform 為超參數調校工作執行的[試驗數量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning#understanding-trials)。

   5. 在 **Maximum number of parallel trials** 欄位中，指定您想[讓 Agent Platform 同時執行的試驗數量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning#parallel-trials)。

   6. 在 **Search algorithm** 下拉式清單中，指定 Agent Platform 要使用的[搜尋演算法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview#search_algorithms)。

      <br />

   7. 請忽略 **Enable early stopping** 切換開關，此開關沒有作用。

   按一下 **Continue**。

   <br />

7. 在 **Compute and pricing** 步驟中，指定下列設定：

   1. 在 **Region** 下拉式清單中，選取「[支援自訂訓練的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)」。

   2. 在 **Worker pool 0** 部分中，指定要用於訓練的[運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute)。

      如果您指定加速器，[請確認您選擇的加速器類型在您選取的區域中可用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#region_considerations)。

      如果您想執行[分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training)，請按一下 **Add more worker pools**，並為每個想新增的工作站集區指定另一組運算資源。

   按一下 **Continue**。
8. 在 **Prediction container** 步驟中，選取 **No prediction container**。

9. 按一下 **Start training**，開始無伺服器訓練管道。

### gcloud

下列步驟說明如何使用 Google Cloud CLI，以相對精簡的設定建立 `HyperparameterTuningJob`。如要瞭解可用於這項工作的所有設定選項，請參閱 [`gcloud ai hp-tuning-jobs create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/create.md.txt)的參考說明文件，以及 [`HyperparameterTuningJob` API 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs.md.txt)。

1. 建立名為 `config.yaml` 的 YAML 檔案，內含您想為新的 `HyerparameterTuningJob` 指定的一些 API 欄位：

   ##### `config.yaml`

   ```yaml
   studySpec:
     metrics:
     - metricId: METRIC_ID
       goal: METRIC_GOAL
     parameters:
     - parameterId: HYPERPARAMETER_ID
       doubleValueSpec:
         minValue: DOUBLE_MIN_VALUE
         maxValue: DOUBLE_MAX_VALUE
   trialJobSpec:
     workerPoolSpecs:
       - machineSpec:
           machineType: MACHINE_TYPE
         replicaCount: 1
         containerSpec:
           imageUri: CUSTOM_CONTAINER_IMAGE_URI
   ```

   請替換下列項目：
   -
     `METRIC_ID`：要最佳化的[超參數指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt#what_hyperparameter_tuning_optimizes)名稱。您的訓練程式碼必須在執行時[回報這項指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#report-metrics)。

   -
     `METRIC_GOAL`：超參數指標的目標，`MAXIMIZE` 或 `MINIMIZE`。

   -
     `HYPERPARAMETER_ID`：要調校的超參數名稱。您的訓練程式碼必須[剖析使用這個名稱的指令列旗標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#command-line-arguments)。在這個範例中，超參數必須採用浮點數值。瞭解其他[超參數資料類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt#data-types)。

   - `DOUBLE_MIN_VALUE`：您想讓 Agent Platform 為這個超參數嘗試的最小值（數字）。

   - `DOUBLE_MAX_VALUE`：您想讓 Agent Platform 為這個超參數嘗試的最大值（數字）。

   -
     `MACHINE_TYPE`：要用於訓練的 [VM 類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。

   -
     `CUSTOM_CONTAINER_IMAGE_URI`：含有訓練程式碼的 Docker 容器映像檔的 URI。瞭解如何[建立自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)。

     在這個範例中，您必須使用自訂容器。`HyperparameterTuningJob` 資源也支援改用[ Python 來源發行版中的訓練程式碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)，而非自訂容器。
2. 在與 `config.yaml` 檔案相同的目錄中，執行下列殼層指令：

   ```bash
   gcloud ai hp-tuning-jobs create \
       --region=LOCATION \
       --display-name=DISPLAY_NAME \
       --max-trial-count=MAX_TRIAL_COUNT \
       --parallel-trial-count=PARALLEL_TRIAL_COUNT \
       --config=config.yaml
   ```

   請替換下列項目：
   -
     `LOCATION`：您想建立 `HyperparameterTuningJob` 的區域。請使用[支援無伺服器訓練的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。

   -
     `DISPLAY_NAME`：您為 `HyperparameterTuningJob` 選擇的容易記住的顯示名稱。請參閱 [REST 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs.md.txt)。

   -
     `MAX_TRIAL_COUNT`：要執行的[試驗數量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#understanding-trials)。

   -
     `PARALLEL_TRIAL_COUNT`：要[平行執行的試驗數量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#parallel-trials)。

### REST

請使用下列程式碼範例，透過 [`hyperparameterTuningJob` 資源的 `create` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/create)建立超參數調校工作。


使用任何請求資料之前，請先進行下列替換：

- `LOCATION`：您想建立 `HyperparameterTuningJob` 的區域。請使用[支援無伺服器訓練的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var translate="no">PROJECT</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 。
- `DISPLAY_NAME`：您為 `HyperparameterTuningJob` 選擇的容易記住的顯示名稱。請參閱 [REST 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs.md.txt)。
- 指定您的指標：
  - `METRIC_ID`：要最佳化的[超參數指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt#what_hyperparameter_tuning_optimizes)名稱。您的訓練程式碼必須在執行時[回報這項指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#report-metrics)。
  - `METRIC_GOAL`：超參數指標的目標，`MAXIMIZE` 或 `MINIMIZE`。
- 指定您的超參數：
  - `HYPERPARAMETER_ID`：要調校的超參數名稱。您的訓練程式碼必須[剖析使用這個名稱的指令列旗標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#command-line-arguments)。
  - <var translate="no">PARAMETER_SCALE</var>：（選用）參數的縮放方式。CATEGORICAL 參數請留空。可以是 `UNIT_LINEAR_SCALE`、`UNIT_LOG_SCALE`、`UNIT_REVERSE_LOG_SCALE` 或 `SCALE_TYPE_UNSPECIFIED`
  - 如果這個超參數的類型為 DOUBLE，請指定這個超參數的最小值（<var translate="no">DOUBLE_MIN_VALUE</var>）與最大值（<var translate="no">DOUBLE_MAX_VALUE</var>）。
  - 如果這個超參數的類型為 INTEGER，請指定這個超參數的最小值（<var translate="no">INTEGER_MIN_VALUE</var>）與最大值（<var translate="no">INTEGER_MAX_VALUE</var>）。
  - 如果這個超參數的類型為 CATEGORICAL，請將可接受的值（<var translate="no">CATEGORICAL_VALUES</var>）指定為字串陣列。
  - 如果這個超參數的類型為 DISCRETE，請將可接受的值（<var translate="no">DISCRETE_VALUES</var>）指定為數字陣列。
  - 指定條件式超參數。當父項超參數的值符合您指定的條件時，條件式超參數便會加入試驗。進一步瞭解[條件式超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt#conditional_hyperparameters)。
    - <var translate="no">CONDITIONAL_PARAMETER</var>：條件式參數的 `ParameterSpec`。這個規格包含參數名稱、縮放方式、值範圍，以及所有取決於這個超參數的條件式參數。
    - 如果父項超參數的類型為 INTEGER，請將整數清單指定為 <var translate="no">INTEGERS_TO_MATCH</var>。如果父項超參數的值符合其中一個指定的值，這個條件式參數便會加入試驗。
    - 如果父項超參數的類型為 CATEGORICAL，請將類別清單指定為 <var translate="no">CATEGORIES_TO_MATCH</var>。如果父項超參數的值符合其中一個指定的值，這個條件式參數便會加入試驗。
    - 如果父項超參數的類型為 DISCRETE，請將整數清單指定為 <var translate="no">DISCRETE_VALUES_TO_MATCH</var>。如果父項超參數的值符合其中一個指定的值，這個條件式參數便會加入試驗。
- <var translate="no">ALGORITHM</var>：（選用）這個超參數調校工作中要使用的搜尋演算法。可以是 `ALGORITHM_UNSPECIFIED`、`GRID_SEARCH` 或 `RANDOM_SEARCH`。
- `MAX_TRIAL_COUNT`：要執行的[試驗數量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#understanding-trials)。
- `PARALLEL_TRIAL_COUNT`：要[平行執行的試驗數量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#parallel-trials)。
- <var translate="no">MAX_FAILED_TRIAL_COUNT</var>：在超參數調校工作失敗之前，可以失敗的工作數量。
- 定義試驗自訂訓練工作：
  - `MACHINE_TYPE`：要用於訓練的 [VM 類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。
  - <var translate="no">ACCELERATOR_TYPE</var>：（選用）要附加至每次試驗的加速器類型。
  - <var translate="no">ACCELERATOR_COUNT</var>：（選用）要附加至每次試驗的加速器數量。
  - <var translate="no">REPLICA_COUNT</var>：每次試驗要使用的工作站複本數量。
  - 如果您的訓練應用程式在自訂容器中執行，請指定下列項目：
    - `CUSTOM_CONTAINER_IMAGE_URI`：含有訓練程式碼的 Docker 容器映像檔的 URI。瞭解如何[建立自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)。
    - <var translate="no">CUSTOM_CONTAINER_COMMAND</var>：（選用）容器啟動時要叫用的指令。這個指令會覆寫容器的預設進入點。
    - <var translate="no">CUSTOM_CONTAINER_ARGS</var>：（選用）啟動容器時要傳遞的引數。
  - 如果您的訓練應用程式是 Python 套件，在預先建置容器中執行，請指定下列項目：
    - <var translate="no">PYTHON_PACKAGE_EXECUTOR_IMAGE_URI</var>：執行所提供 Python 套件的容器映像檔的 URI。進一步瞭解[訓練用預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)。
    - <var translate="no">PYTHON_PACKAGE_URIS</var>：Python 套件檔案（訓練程式及其相依套件）的 Cloud Storage 位置。套件 URI 數量上限為 100。
    - <var translate="no">PYTHON_MODULE</var>：安裝套件後要執行的 Python 模組名稱。
    - <var translate="no">PYTHON_PACKAGE_ARGS</var>：（選用）要傳遞給 Python 模組的指令列引數。
  - <var translate="no">SERVICE_ACCOUNT</var>：（選用）Agent Platform 用來執行程式碼的服務帳戶。進一步瞭解[附加自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)。
  - <var translate="no">TIMEOUT</var>：（選用）每次試驗的最長執行時間。
- 指定您想套用至這個超參數調校工作的任何標籤的 <var translate="no">LABEL_NAME</var> 與 <var translate="no">LABEL_VALUE</var>。

HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/hyperparameterTuningJobs
```


請求 JSON 主體：

```
{
  "displayName": DISPLAY_NAME,
  "studySpec": {
    "metrics": [
      {
        "metricId": METRIC_ID,
        "goal": METRIC_GOAL
      }
    ],
    "parameters": [
      {
        "parameterId": PARAMETER_ID,
        "scaleType": PARAMETER_SCALE,

        // Union field parameter_value_spec can be only one of the following:
        "doubleValueSpec": {
            "minValue": DOUBLE_MIN_VALUE,
            "maxValue": DOUBLE_MAX_VALUE
        },
        "integerValueSpec": {
            "minValue": INTEGER_MIN_VALUE,
            "maxValue": INTEGER_MAX_VALUE
        },
        "categoricalValueSpec": {
            "values": [
              CATEGORICAL_VALUES
            ]
        },
        "discreteValueSpec": {
            "values": [
              DISCRETE_VALUES
            ]
        }
        // End of list of possible types for union field parameter_value_spec.

        "conditionalParameterSpecs": [
            "parameterSpec": {
              CONDITIONAL_PARAMETER
            }

            // Union field parent_value_condition can be only one of the following:
            "parentIntValues": {
                "values": [INTEGERS_TO_MATCH]
            }
            "parentCategoricalValues": {
                "values": [CATEGORIES_TO_MATCH]
            }
            "parentDiscreteValues": {
                "values": [DISCRETE_VALUES_TO_MATCH]
            }
            // End of list of possible types for union field parent_value_condition.
        ]
      }
    ],
    "ALGORITHM": ALGORITHM
  },
  "maxTrialCount": MAX_TRIAL_COUNT,
  "parallelTrialCount": PARALLEL_TRIAL_COUNT,
  "maxFailedTrialCount": MAX_FAILED_TRIAL_COUNT,
  "trialJobSpec": {
      "workerPoolSpecs": [
        {
          "machineSpec": {
            "machineType": MACHINE_TYPE,
            "acceleratorType": ACCELERATOR_TYPE,
            "acceleratorCount": ACCELERATOR_COUNT
          },
          "replicaCount": REPLICA_COUNT,

          // Union field task can be only one of the following:
          "containerSpec": {
            "imageUri": CUSTOM_CONTAINER_IMAGE_URI,
            "command": [
              CUSTOM_CONTAINER_COMMAND
            ],
            "args": [
              CUSTOM_CONTAINER_ARGS
            ]
          },
          "pythonPackageSpec": {
            "executorImageUri": PYTHON_PACKAGE_EXECUTOR_IMAGE_URI,
            "packageUris": [
              PYTHON_PACKAGE_URIS
            ],
            "pythonModule": PYTHON_MODULE,
            "args": [
              PYTHON_PACKAGE_ARGS
            ]
          }
          // End of list of possible types for union field task.
        }
      ],
      "scheduling": {
        "TIMEOUT": TIMEOUT
      },
      "serviceAccount": SERVICE_ACCOUNT
  },
  "labels": {
    LABEL_NAME_1": LABEL_VALUE_1,
    LABEL_NAME_2": LABEL_VALUE_2
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，系統會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/hyperparameterTuningJobs"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/hyperparameterTuningJobs" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/12345/locations/us-central1/hyperparameterTuningJobs/6789",
  "displayName": "myHyperparameterTuningJob",
  "studySpec": {
    "metrics": [
      {
        "metricId": "myMetric",
        "goal": "MINIMIZE"
      }
    ],
    "parameters": [
      {
        "parameterId": "myParameter1",
        "integerValueSpec": {
          "minValue": "1",
          "maxValue": "128"
        },
        "scaleType": "UNIT_LINEAR_SCALE"
      },
      {
        "parameterId": "myParameter2",
        "doubleValueSpec": {
          "minValue": 1e-07,
          "maxValue": 1
        },
        "scaleType": "UNIT_LINEAR_SCALE"
      }
    ],
    "ALGORITHM": "RANDOM_SEARCH"
  },
  "maxTrialCount": 20,
  "parallelTrialCount": 1,
  "trialJobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "n1-standard-4"
        },
        "replicaCount": "1",
        "pythonPackageSpec": {
          "executorImageUri": "us-docker.pkg.dev/vertex-ai/training/training-tf-cpu.2-1:latest",
          "packageUris": [
            "gs://my-bucket/my-training-application/trainer.tar.bz2"
          ],
          "pythonModule": "my-trainer.trainer"
        }
      }
    ]
  }
}
```

### Java


嘗試這個範例之前，請依照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定操作說明進行操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java
import com.google.cloud.aiplatform.v1.AcceleratorType;
import com.google.cloud.aiplatform.v1.CustomJobSpec;
import com.google.cloud.aiplatform.v1.HyperparameterTuningJob;
import com.google.cloud.aiplatform.v1.JobServiceClient;
import com.google.cloud.aiplatform.v1.JobServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.MachineSpec;
import com.google.cloud.aiplatform.v1.PythonPackageSpec;
import com.google.cloud.aiplatform.v1.StudySpec;
import com.google.cloud.aiplatform.v1.StudySpec.MetricSpec;
import com.google.cloud.aiplatform.v1.StudySpec.MetricSpec.GoalType;
import com.google.cloud.aiplatform.v1.StudySpec.ParameterSpec;
import com.google.cloud.aiplatform.v1.StudySpec.ParameterSpec.ConditionalParameterSpec;
import com.google.cloud.aiplatform.v1.StudySpec.ParameterSpec.ConditionalParameterSpec.DiscreteValueCondition;
import com.google.cloud.aiplatform.v1.StudySpec.ParameterSpec.DiscreteValueSpec;
import com.google.cloud.aiplatform.v1.StudySpec.ParameterSpec.DoubleValueSpec;
import com.google.cloud.aiplatform.v1.StudySpec.ParameterSpec.ScaleType;
import com.google.cloud.aiplatform.v1.WorkerPoolSpec;
import java.io.IOException;
import java.util.Arrays;

public class CreateHyperparameterTuningJobPythonPackageSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String displayName = "DISPLAY_NAME";
    String executorImageUri = "EXECUTOR_IMAGE_URI";
    String packageUri = "PACKAGE_URI";
    String pythonModule = "PYTHON_MODULE";
    createHyperparameterTuningJobPythonPackageSample(
        project, displayName, executorImageUri, packageUri, pythonModule);
  }

  static void createHyperparameterTuningJobPythonPackageSample(
      String project,
      String displayName,
      String executorImageUri,
      String packageUri,
      String pythonModule)
      throws IOException {
    JobServiceSettings settings =
        JobServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (JobServiceClient client = JobServiceClient.create(settings)) {
      // study spec
      MetricSpec metric =
          MetricSpec.newBuilder().setMetricId("val_rmse").setGoal(GoalType.MINIMIZE).build();

      // decay
      DoubleValueSpec doubleValueSpec =
          DoubleValueSpec.newBuilder().setMinValue(1e-07).setMaxValue(1).build();
      ParameterSpec parameterDecaySpec =
          ParameterSpec.newBuilder()
              .setParameterId("decay")
              .setDoubleValueSpec(doubleValueSpec)
              .setScaleType(ScaleType.UNIT_LINEAR_SCALE)
              .build();
      Double[] decayValues = {32.0, 64.0};
      DiscreteValueCondition discreteValueDecay =
          DiscreteValueCondition.newBuilder().addAllValues(Arrays.asList(decayValues)).build();
      ConditionalParameterSpec conditionalParameterDecay =
          ConditionalParameterSpec.newBuilder()
              .setParameterSpec(parameterDecaySpec)
              .setParentDiscreteValues(discreteValueDecay)
              .build();

      // learning rate
      ParameterSpec parameterLearningSpec =
          ParameterSpec.newBuilder()
              .setParameterId("learning_rate")
              .setDoubleValueSpec(doubleValueSpec) // Use the same min/max as for decay
              .setScaleType(ScaleType.UNIT_LINEAR_SCALE)
              .build();

      Double[] learningRateValues = {4.0, 8.0, 16.0};
      DiscreteValueCondition discreteValueLearning =
          DiscreteValueCondition.newBuilder()
              .addAllValues(Arrays.asList(learningRateValues))
              .build();
      ConditionalParameterSpec conditionalParameterLearning =
          ConditionalParameterSpec.newBuilder()
              .setParameterSpec(parameterLearningSpec)
              .setParentDiscreteValues(discreteValueLearning)
              .build();

      // batch size
      Double[] batchSizeValues = {4.0, 8.0, 16.0, 32.0, 64.0, 128.0};

      DiscreteValueSpec discreteValueSpec =
          DiscreteValueSpec.newBuilder().addAllValues(Arrays.asList(batchSizeValues)).build();
      ParameterSpec parameter =
          ParameterSpec.newBuilder()
              .setParameterId("batch_size")
              .setDiscreteValueSpec(discreteValueSpec)
              .setScaleType(ScaleType.UNIT_LINEAR_SCALE)
              .addConditionalParameterSpecs(conditionalParameterDecay)
              .addConditionalParameterSpecs(conditionalParameterLearning)
              .build();

      // trial_job_spec
      MachineSpec machineSpec =
          MachineSpec.newBuilder()
              .setMachineType("n1-standard-4")
              .setAcceleratorType(AcceleratorType.NVIDIA_TESLA_T4)
              .setAcceleratorCount(1)
              .build();

      PythonPackageSpec pythonPackageSpec =
          PythonPackageSpec.newBuilder()
              .setExecutorImageUri(executorImageUri)
              .addPackageUris(packageUri)
              .setPythonModule(pythonModule)
              .build();

      WorkerPoolSpec workerPoolSpec =
          WorkerPoolSpec.newBuilder()
              .setMachineSpec(machineSpec)
              .setReplicaCount(1)
              .setPythonPackageSpec(pythonPackageSpec)
              .build();

      StudySpec studySpec =
          StudySpec.newBuilder()
              .addMetrics(metric)
              .addParameters(parameter)
              .setAlgorithm(StudySpec.Algorithm.RANDOM_SEARCH)
              .build();
      CustomJobSpec trialJobSpec =
          CustomJobSpec.newBuilder().addWorkerPoolSpecs(workerPoolSpec).build();
      // hyperparameter_tuning_job
      HyperparameterTuningJob hyperparameterTuningJob =
          HyperparameterTuningJob.newBuilder()
              .setDisplayName(displayName)
              .setMaxTrialCount(4)
              .setParallelTrialCount(2)
              .setStudySpec(studySpec)
              .setTrialJobSpec(trialJobSpec)
              .build();
      LocationName parent = LocationName.of(project, location);
      HyperparameterTuningJob response =
          client.createHyperparameterTuningJob(parent, hyperparameterTuningJob);
      System.out.format("response: %s\n", response);
      System.out.format("Name: %s\n", response.getName());
    }
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).

    from google.cloud import aiplatform

    from google.cloud.aiplatform import hyperparameter_tuning as hpt


    def create_hyperparameter_tuning_job_sample(
        project: str,
        location: str,
        staging_bucket: str,
        display_name: str,
        container_uri: str,
    ):
        aiplatform.init(project=project, location=location, staging_bucket=staging_bucket)

        worker_pool_specs = [
            {
                "machine_spec": {
                    "machine_type": "n1-standard-4",
                    "accelerator_type": "NVIDIA_TESLA_K80",
                    "accelerator_count": 1,
                },
                "replica_count": 1,
                "container_spec": {
                    "image_uri": container_uri,
                    "command": [],
                    "args": [],
                },
            }
        ]

        custom_job = aiplatform.CustomJob(
            display_name='custom_job',
            worker_pool_specs=worker_pool_specs,
        )

        hpt_job = aiplatform.HyperparameterTuningJob(
            display_name=display_name,
            custom_job=custom_job,
            metric_spec={
                'loss': 'minimize',
            },
            parameter_spec={
                'lr': hpt.DoubleParameterSpec(min=0.001, max=0.1, scale='log'),
                'units': hpt.IntegerParameterSpec(min=4, max=128, scale='linear'),
                'activation': hpt.CategoricalParameterSpec(values=['relu', 'selu']),
                'batch_size': hpt.DiscreteParameterSpec(values=[128, 256], scale='linear')
            },
            max_trial_count=128,
            parallel_trial_count=8,
            labels={'my_key': 'my_value'},
        )

        hpt_job.run()

        print(hpt_job.resource_name)
        return hpt_job

## 超參數訓練工作設定

超參數調校工作會執行訓練應用程式的多個試驗，使用不同的超參數組合來搜尋最佳組合，以最佳化您的指標。

設定超參數調校工作時，您必須指定下列詳細資料：

- 要調校的超參數，以及要用來評估試驗的指標。

  [進一步瞭解如何選取超參數與指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt)。
- 這個調校工作要執行的試驗數量的詳細資料，例如：

  - [要執行的試驗數量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#understanding-trials)。
  - [可以平行執行的試驗數量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#parallel-trials)。
  - [在工作提早停止之前，允許失敗的試驗數量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning#failed-trials)。
- 每次試驗所執行的無伺服器訓練工作的詳細資料，例如：

  - 試驗工作執行的[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)，以及工作使用的加速器。

    > [!NOTE]
    > **注意：**Gemini Enterprise Agent Platform 不支援需要 TPU 的超參數調校工作。

  - 自訂容器或 Python 套件工作的詳細資料。

    [進一步瞭解訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt)。

### 限制試驗數量

請決定您想允許服務執行的試驗數量，並在 [HyperparameterTuningJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs.md.txt#resource:-hyperparametertuningjob) 物件中設定 `maxTrialCount` 值。

決定允許執行多少次試驗時，有兩個相互競爭的考量：

- 時間（以及因此產生的費用）
- 準確度

增加試驗數量通常會產生更好的結果，但並非總是如此。通常在達到某個點之後，效益會遞減，額外的試驗對準確度的影響很小或沒有影響。在開始執行包含大量試驗的工作之前，您可以先從少量試驗開始，評估所選超參數對模型準確度的影響。

為了充分運用超參數調校，您設定的最大值不應低於所用超參數數量的十倍。

### 平行試驗

您可以設定 `parallelTrialCount`，指定可以平行執行的試驗數量，設定位置在 [HyperparameterTuningJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs.md.txt#resource:-hyperparametertuningjob)。

平行執行試驗的好處是可以縮短訓練工作所需的時間（實際時間——所需的總處理時間通常不會改變）。不過，平行執行可能會降低調校工作的整體效果。這是因為超參數調校會使用先前試驗的結果，為後續試驗的超參數指派值。平行執行時，有些試驗會在仍在執行的試驗尚未產生結果的情況下就開始。

如果您使用平行試驗，超參數調校服務會佈建多個訓練處理叢集（如果是單一程序訓練器，則為多部個別機器）。您為工作設定的工作站集區規格會用於每個個別的訓練叢集。

### 處理失敗的試驗

如果超參數調校試驗因錯誤而結束，您可能想提早結束訓練工作。請在 [HyperparameterTuningJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs.md.txt#resource:-hyperparametertuningjob) 中設定 `maxFailedTrialCount` 欄位，指定您想允許的失敗試驗數量。在這個數量的試驗失敗後，Agent Platform 會結束訓練工作。`maxFailedTrialCount` 值必須小於或等於 `maxTrialCount`。

如果您未設定 `maxFailedTrialCount`，或將其設為 `0`，Agent Platform 會使用下列規則處理失敗的試驗：

- 如果工作的第一個試驗失敗，Agent Platform 會立即結束工作。第一次試驗期間失敗，表示訓練程式碼有問題，因此後續試驗也很可能失敗。結束工作可讓您診斷問題，而不必等待更多試驗並產生更多費用。
- 如果第一個試驗成功，Agent Platform 可能會根據下列其中一個條件，在後續試驗失敗後結束工作：
  - 失敗試驗的數量已變得過高。
  - 失敗試驗與成功試驗的比例已變得過高。

這些規則可能會變更。如要確保特定行為，請設定 `maxFailedTrialCount` 欄位。

## 管理超參數調校工作

下列各節說明如何管理超參數調校工作。

### 擷取超參數調校工作的相關資訊

下列程式碼範例示範如何擷取超參數調校工作。

### gcloud

請使用 [`gcloud ai hp-tuning-jobs describe` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/describe.md.txt)：

```bash
gcloud ai hp-tuning-jobs describe ID_OR_NAME \
    --region=LOCATION
```

請替換下列項目：

-

  `ID_OR_NAME`：`HyperparameterTuningJob` 的[名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/get.md.txt)或數字 ID。（ID 是名稱的最後一部分。）

  您可能在建立 `HyperparameterTuningJob` 時看過 ID 或名稱。如果您不知道 ID 或名稱，可以執行 [`gcloud ai hp-tuning-jobs list` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/list.md.txt)，尋找適當的資源。

  <br />

-
  `LOCATION`：建立 `HyperparameterTuningJob` 的區域。

### REST

請使用下列程式碼範例，透過 [`hyperparameterTuningJob` 資源的 `get` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/get)擷取超參數調校工作。


使用任何請求資料之前，請先進行下列替換：

- `LOCATION`：建立 `HyperparameterTuningJob` 的區域。
- <var translate="no">NAME</var>：超參數調校工作的名稱。工作名稱使用下列格式 `projects/{project}/LOCATIONS/{LOCATION}/hyperparameterTuningJobs/{hyperparameterTuningJob}`。


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/NAME
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，系統會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


請執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/NAME"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/NAME" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/12345/LOCATIONs/us-central1/hyperparameterTuningJobs/6789",
  "displayName": "my-hyperparameter-tuning-job",
  "studySpec": {
    "metrics": [
      {
        "metricId": "my_metric",
        "goal": "MINIMIZE"
      }
    ],
    "parameters": [
      {
        "parameterId": "my_parameter",
        "doubleValueSpec": {
          "minValue": 1e-05,
          "maxValue": 1
        }
      }
    ]
  },
  "maxTrialCount": 3,
  "parallelTrialCount": 1,
  "trialJobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "n1-standard-4"
        },
        "replicaCount": "1",
        "pythonPackageSpec": {
          "executorImageUri": "us-docker.pkg.dev/vertex-ai/training/training-tf-cpu.2-1:latest",
          "packageUris": [
            "gs://my-bucket/my-training-application/trainer.tar.bz2"
          ],
          "pythonModule": "my-trainer.trainer"
        }
      }
    ]
  },
  "trials": [
    {
      "id": "2",
      "state": "SUCCEEDED",
      "parameters": [
        {
          "parameterId": "my_parameter",
          "value": 0.71426874725564571
        }
      ],
      "finalMeasurement": {
        "stepCount": "2",
        "metrics": [
          {
            "metricId": "my_metric",
            "value": 0.30007445812225342
          }
        ]
      },
      "startTime": "2020-09-09T23:39:15.549112551Z",
      "endTime": "2020-09-09T23:47:08Z"
    },
    {
      "id": "3",
      "state": "SUCCEEDED",
      "parameters": [
        {
          "parameterId": "my_parameter",
          "value": 0.3078893356622992
        }
      ],
      "finalMeasurement": {
        "stepCount": "2",
        "metrics": [
          {
            "metricId": "my_metric",
            "value": 0.30000102519989014
          }
        ]
      },
      "startTime": "2020-09-09T23:49:22.451699360Z",
      "endTime": "2020-09-09T23:57:15Z"
    },
    {
      "id": "1",
      "state": "SUCCEEDED",
      "parameters": [
        {
          "parameterId": "my_parameter",
          "value": 0.500005
        }
      ],
      "finalMeasurement": {
        "stepCount": "2",
        "metrics": [
          {
            "metricId": "my_metric",
            "value": 0.30005377531051636
          }
        ]
      },
      "startTime": "2020-09-09T23:23:12.283374629Z",
      "endTime": "2020-09-09T23:36:56Z"
    }
  ],
  "state": "JOB_STATE_SUCCEEDED",
  "createTime": "2020-09-09T23:22:31.777386Z",
  "startTime": "2020-09-09T23:22:34Z",
  "endTime": "2020-09-10T01:31:24.271307Z",
  "updateTime": "2020-09-10T01:31:24.271307Z"
}
```

### Java


嘗試這個範例之前，請依照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定操作說明進行操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java
import com.google.cloud.aiplatform.v1.HyperparameterTuningJob;
import com.google.cloud.aiplatform.v1.HyperparameterTuningJobName;
import com.google.cloud.aiplatform.v1.JobServiceClient;
import com.google.cloud.aiplatform.v1.JobServiceSettings;
import java.io.IOException;

public class GetHyperparameterTuningJobSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String hyperparameterTuningJobId = "HYPERPARAMETER_TUNING_JOB_ID";
    getHyperparameterTuningJobSample(project, hyperparameterTuningJobId);
  }

  static void getHyperparameterTuningJobSample(String project, String hyperparameterTuningJobId)
      throws IOException {
    JobServiceSettings settings =
        JobServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (JobServiceClient client = JobServiceClient.create(settings)) {
      HyperparameterTuningJobName name =
          HyperparameterTuningJobName.of(project, location, hyperparameterTuningJobId);
      HyperparameterTuningJob response = client.getHyperparameterTuningJob(name);
      System.out.format("response: %s\n", response);
    }
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).

    # Copyright 2022 Google LLC
    #
    # Licensed under the Apache License, Version 2.0 (the "License");
    # you may not use this file except in compliance with the License.
    # You may obtain a copy of the License at
    #
    #     https://www.apache.org/licenses/LICENSE-2.0
    #
    # Unless required by applicable law or agreed to in writing, software
    # distributed under the License is distributed on an "AS IS" BASIS,
    # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
    # See the License for the specific language governing permissions and
    # limitations under the License.

    from google.cloud import aiplatform


    def get_hyperparameter_tuning_job_sample(
        project: str,
        hyperparameter_tuning_job_id: str,
        location: str = "us-central1",
    ):

        aiplatform.init(project=project, location=location)

        hpt_job = aiplatform.HyperparameterTuningJob.get(
            resource_name=hyperparameter_tuning_job_id,
        )

        return hpt_job


### 取消超參數調校工作

下列程式碼範例示範如何取消超參數調校工作。

### gcloud

請使用 [`gcloud ai hp-tuning-jobs cancel` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/cancel.md.txt)：

```bash
gcloud ai hp-tuning-jobs cancel ID_OR_NAME \
    --region=LOCATION
```

請替換下列項目：

-

  `ID_OR_NAME`：`HyperparameterTuningJob` 的[名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/cancel.md.txt)或數字 ID。（ID 是名稱的最後一部分。）

  您可能在建立 `HyperparameterTuningJob` 時看過 ID 或名稱。如果您不知道 ID 或名稱，可以執行 [`gcloud ai hp-tuning-jobs list` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/list.md.txt)，尋找適當的資源。

  <br />

-
  `LOCATION`：建立 `HyperparameterTuningJob` 的區域。

### REST

請使用下列程式碼範例，透過 [`hyperparameterTuningJob` 資源的 `cancel` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/cancel)取消超參數調校工作。


使用任何請求資料之前，請先進行下列替換：

- `LOCATION`：建立 `HyperparameterTuningJob` 的區域。
- <var translate="no">NAME</var>：超參數調校工作的名稱。工作名稱使用下列格式 `projects/{project}/locations/{location}/hyperparameterTuningJobs/{hyperparameterTuningJob}`。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/NAME:cancel
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，系統會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


請執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION-aiplatform.googleapis.com/v1/NAME:cancel"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/NAME:cancel" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 與空回應。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).

    from google.cloud import aiplatform


    def cancel_hyperparameter_tuning_job_sample(
        project: str,
        hyperparameter_tuning_job_id: str,
        location: str = "us-central1",
    ):

        aiplatform.init(project=project, location=location)

        hpt_job = aiplatform.HyperparameterTuningJob.get(
            resource_name=hyperparameter_tuning_job_id,
        )

        hpt_job.cancel()

### 刪除超參數調校工作

下列程式碼範例示範如何使用 Agent Platform SDK for Python 與 REST API 刪除超參數調校工作。

### REST

請使用下列程式碼範例，透過 [`hyperparameterTuningJob` 資源的 `delete` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/delete)刪除超參數調校工作。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：您的區域。
- <var translate="no">NAME</var>：超參數調校工作的名稱。工作名稱使用下列格式 `projects/{project}/LOCATIONs/{LOCATION}/hyperparameterTuningJobs/{hyperparameterTuningJob}`。


HTTP 方法與網址：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1/NAME
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，系統會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


請執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/NAME"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/NAME" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 與空回應。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).

    from google.cloud import aiplatform


    def delete_hyperparameter_tuning_job_sample(
        project: str,
        hyperparameter_tuning_job_id: str,
        location: str = "us-central1",
    ):

        aiplatform.init(project=project, location=location)

        hpt_job = aiplatform.HyperparameterTuningJob.get(
            resource_name=hyperparameter_tuning_job_id,
        )

        hpt_job.delete()

## 後續步驟

- 進一步瞭解[超參數調校涉及的概念](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview)。
- 瞭解如何[根據資源可用性排程無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/schedule-jobs-dws.md.txt)。
