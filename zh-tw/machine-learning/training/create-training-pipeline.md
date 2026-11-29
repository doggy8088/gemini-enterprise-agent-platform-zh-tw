---
title: "建立訓練管道"
original_title: "Create a Training Pipeline"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline"
lastmod: "2026-11-20T00:25:09+00:00"
---

訓練管道可讓您執行自訂機器學習 (ML) 訓練，並根據訓練輸出自動建立 `Model` 資源。

如果您的工作只涉及執行訓練工作並自動建立模型資源，而無須編排完整的工作流程，那麼使用本文件所述的獨立訓練管道可能就足夠了。不過，如果您的目標是建構穩健、自動化且可重複的端對端 ML 生命週期，包含多個步驟（例如資料處理、訓練、評估、部署或監控），建議使用 [Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)，因為它是為工作流程編排而設計的。

## 建立管道之前

在 Agent Platform 上建立訓練管道之前，您需要先建立 [Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)或[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)，以定義要在 Agent Platform 上執行的訓練程式碼與相依性。如果您使用 PyTorch、TensorFlow、scikit-learn 或 XGBoost 建立 Python 訓練應用程式，可以使用我們的預先建置容器來執行程式碼。如果您不確定該選擇哪種選項，請參閱[訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt)以瞭解詳情。

## 訓練管道選項

「訓練管道」會將訓練工作與其他步驟封裝在一起。本指南說明兩種不同的訓練管道：

- 啟動 `CustomJob` 並將產生的模型上傳至 Agent Platform
- 啟動超參數調校工作並將產生的模型上傳至 Agent Platform

此外，您也可以在訓練管道中使用 。
進一步瞭解如何設定訓練管道以[使用受管理資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline#managed-dataset)。

### `CustomJob` 包含的內容

建立「自訂工作」時，您需要指定 Agent Platform 執行訓練程式碼所需的設定，包括：

- 一個用於單節點訓練的工作站區 ([`WorkerPoolSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#workerpoolspec))，或用於分散式訓練的多個工作站區
- 用於設定工作排程的選用設定 ([`Scheduling`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#scheduling))、[為訓練程式碼設定特定環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#environment-variables)、[使用自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account)，以及[使用 VPC Network Peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)

在工作站區中，您可以指定下列設定：

- [機器類型與加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)
- [工作站區執行之訓練程式碼類型的設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings)：Python 訓練應用程式 ([`PythonPackageSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#pythonpackagespec)) 或自訂容器 ([`ContainerSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#containerspec))

如果您想在 Vertex AI Training 管道之外建立獨立的自訂工作，請參閱[自訂工作指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)。

### 設定管道以使用受管理資料集

在訓練管道中，您可以將無伺服器訓練工作或超參數調校工作設定為使用受管理資料集。受管理資料集可讓您將資料集與訓練應用程式及模型一起管理。

如要在訓練管道中使用受管理資料集：

1. [建立資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt)。
2. 更新訓練應用程式以使用受管理資料集。進一步資訊請參閱 [Agent Platform 如何將資料集傳遞給訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-managed-datasets)。
3. 建立訓練管道時指定受管理資料集。例如，如果您使用 REST API 建立訓練管道，請在 `inputDataConfig` 區段中指定資料集設定。

   您必須在建立資料集的同一區域中建立訓練管道。

如需進一步瞭解，請參閱 [`TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt) 的 API 參考資料。

### 設定分散式訓練

在訓練管道中，您可以指定多個工作站區，將無伺服器訓練工作或超參數調校工作設定為分散式訓練。

本頁所有範例顯示的都是使用一個工作站區的單一副本訓練工作。如要修改為分散式訓練：

- 使用第一個工作站區設定主要副本，並將副本計數設為 1。
- 新增更多工作站區，以設定工作站副本、參數伺服器副本或評估器副本，前提是您的機器學習框架支援這些額外的叢集工作以進行分散式訓練。

進一步瞭解[如何使用分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)。

## CustomJob 與模型上傳

這個訓練管道會將自訂工作封裝起來，並加入一個方便的步驟，讓您在訓練後更輕鬆地將模型部署至 Agent Platform。這個訓練管道主要做兩件事：

1. 訓練管道會建立 `CustomJob` 資源。自訂工作會使用您指定的運算資源來執行訓練應用程式。

2. 自訂工作完成後，訓練管道會在您為 Cloud Storage 值區指定的輸出目錄中，尋找訓練應用程式建立的模型構件。它會使用這些構件來建立「模型」資源，為您後續進行[模型部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)做好準備。

設定模型構件位置有兩種不同的方法：

- 如果您為訓練工作設定了 [`baseOutputDirectory`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#FIELDS.base_output_directory)，請確認訓練程式碼會使用 Agent Platform 設定的 [`$AIP_MODEL_DIR` 環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#environment-variables)，將模型構件儲存至該位置。訓練工作完成後，Agent Platform 會在 `gs://BASE_OUTPUT_DIRECTORY/model` 中搜尋產生的模型構件。

  <br />

  **Note** : 如果您使用 Agent Platform SDK for Python，可以省略 `base_output_dir` 屬性。在這種情況下，Gemini Enterprise Agent Platform 會將模型構件輸出至暫存目錄中具備時間戳記的目錄。如需詳細資訊，請參閱：

  <br />

  - [`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt)
  - [`CustomContainerTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob.md.txt#google_cloud_aiplatform_CustomContainerTrainingJob_run)
  - [`CustomPythonPackageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob.md.txt#google_cloud_aiplatform_CustomPythonPackageTrainingJob_run)

  <br />

- 如果您設定了 [`modelToUpload.artifactUri` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.artifact_uri)，訓練管道會從該 URI 上傳模型構件。如果您沒有設定 [`baseOutputDirectory`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#FIELDS.base_output_directory)，就必須設定這個欄位。

如果您同時指定 `baseOutputDirectory` 與 `modelToUpload.artifactUri`，Agent Platform 會使用 `modelToUpload.artifactUri`。

如要建立這種類型的訓練管道：

### 主控台

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Training pipelines** 頁面。

   [前往 Training pipelines](https://console.cloud.google.com/agent-platform/training/training-pipelines)
2. 按一下 **Create**，開啟 **Train new model** 窗格。

3. 在 **Training method** 步驟中，指定下列設定：

   1. 如果您想[使用受管理資料集進行訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline#managed-dataset)，請指定 **Dataset** 與 **Annotation set**。

      否則，在 **Dataset** 下拉式清單中，選取 **No managed dataset**。

      <br />

   2. 選取 **Custom training (advanced)**。

   按一下 **Continue**。
4. 在 **Model details** 步驟中，選擇 **Train new model** 或 **Train new version**。如果您選擇訓練新模型，請為模型輸入您選擇的名稱 <var translate="no">MODEL_NAME</var>。按一下 **Continue**。

5. 在 **Training container** 步驟中，指定下列設定：

   1. 選取[要使用 **Prebuilt container** 或 **Custom container**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods#pre-built-custom)進行訓練。

   2. 視您的選擇而定，執行下列其中一項操作：

      - 如果您想使用預先建置容器進行訓練，請提供 Agent Platform 使用您已上傳至 Cloud Storage 的訓練套件所需的資訊：

        1. 使用 **Model framework** 與 **Model framework version** 下拉式清單，指定您想使用的[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)。

        2. 在 **Package location** 欄位中，指定[您已建立並上傳的 Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container) 的 Cloud Storage URI。這個檔案通常以 `.tar.gz` 結尾。

        3. 在 **Python module** 欄位中，輸入[訓練應用程式進入點的模組名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container#python-modules)。

      - 如果您想使用[自訂容器進行訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)，請在 **Container image** 欄位中指定容器映像檔的 Artifact Registry 或 Docker Hub URI。

   3. 在 **Model output directory** 欄位中，指定您有權存取之值區中某個目錄的 Cloud Storage URI。該目錄尚不存在也沒關係。

      這個值會透過 [`baseOutputDirectory` API 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#FIELDS.base_output_directory)傳遞給 Agent Platform，該欄位會設定[訓練應用程式在執行時可以存取的數個環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#environment-variables)。

      訓練結束時，Agent Platform 會在這個 URI 的子目錄中尋找[模型構件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts)，以建立 `Model`。（這個子目錄可供訓練程式碼透過 `AIP_MODEL_DIR` 環境變數存取。）

      <br />

      如果不使用超參數調校，Agent Platform 預期會在 `BASE_OUTPUT_DIRECTORY/model/` 中找到模型構件。

   4. **選用**：在 **Arguments** 欄位中，您可以指定 Agent Platform 在開始執行訓練程式碼時要使用的引數。所有引數合併後的長度上限為 100,000 個字元。這些引數的行為視您使用的容器類型而定：

      - 如果您使用預先建置容器，Agent Platform 會將引數作為命令列旗標傳遞給您的 **Python 模組**。

      - 如果您使用自訂容器，Agent Platform 會[以這些引數覆寫容器的 `CMD` 指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings#configure)。

   按一下 **Continue**。
6. 在 **Hyperparameter tuning** 步驟中，確認未選取 **Enable hyperparameter tuning** 核取方塊。按一下 **Continue**。

7. 在 **Compute and pricing** 步驟中，指定下列設定：

   1. 在 **Region** 下拉式清單中，選取「[支援自訂訓練的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)」

   2. 在 **Worker pool 0** 區段中，指定要用於訓練的[運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute)。

      如果您指定加速器，請[確認您選擇的加速器類型在您選取的區域中可用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#region_considerations)。

      如果您想執行[分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training)，請按一下 **Add more worker pools**，並為您想要的每個額外工作站區指定另一組運算資源。

   按一下 **Continue**。
8. 在 **Prediction container** 步驟中，指定下列設定：

   1. 選取[要使用 **Prebuilt container** 或 **Custom container**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model#container-type)來為訓練好的模型提供預測服務。

   2. 視您的選擇而定，執行下列其中一項操作：

      - 如果您想使用預先建置容器提供預測服務，請使用 **Model framework**、**Model framework version** 與 **Accelerator type** 欄位，選擇要用於預測的[預先建置預測容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers)。

        請將 **Model framework** 與 **Model framework version** 對應至您用於訓練的機器學習框架。只有在您日後想[使用 GPU 進行線上或批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute)時，才需要指定 **Accelerator type**。
      - 如果您想使用自訂容器提供預測服務，請執行下列操作：

        1. 在 **Container image** 欄位中，指定容器映像檔的 [Artifact Registry URI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#publishing)。

        2. 您可以選擇指定 **Command**，以[覆寫容器的 `ENTRYPOINT` 指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container#create-model)。

   3. **Model directory** 欄位包含您先前在 **Training container** 步驟的 **Model output directory** 欄位中設定的值。變更其中任一欄位的效果都相同。請參閱[先前的指示](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt#model-output-directory-False)，進一步瞭解這個欄位。

   4. 將 **Predict schemata** 區段中的欄位留空。

   <br />

9. 按一下 **Start training**，開始無伺服器訓練管道。

### REST

使用下列程式碼範例，透過 [`trainingPipeline` 資源的 `create` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines/create.md.txt)建立訓練管道。

**Note:** 如果您想將此管道設定為建立新的模型「版本」，可以在 `trainingPipeline` 欄位中選擇性地加入 `PARENT_MODEL`。

如需進一步瞭解，請參閱[使用 Gemini Enterprise Agent Platform Model Registry 進行模型版本管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning.md.txt)。


在使用任何要求資料之前，請先替換下列項目：

- <var translate="no">LOCATION_ID</var>：執行訓練程式碼並儲存 `Model` 的區域。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">TRAINING_PIPELINE_NAME</var>：必要項目。trainingPipeline 的顯示名稱。
- 如果訓練應用程式使用 Agent Platform 資料集，請指定下列項目：
  - <var translate="no">DATASET_ID</var>：資料集的 ID。
  - <var translate="no">ANNOTATIONS_FILTER</var>：依您指定的註解篩選資料集。
  - <var translate="no">ANNOTATION_SCHEMA_URI</var>：依指定的註解結構定義 URI 篩選資料集。
  - 使用下列其中一種選項，指定如何將資料項目分割為訓練集、驗證集與測試集。
    - 如要根據定義各集合大小的比例來分割資料集，請指定下列項目：
      - <var translate="no">TRAINING_FRACTION</var>：要用來訓練模型的資料集比例。
      - <var translate="no">VALIDATION_FRACTION</var>：要用來驗證模型的資料集比例。
      - <var translate="no">TEST_FRACTION</var>：要用來評估模型的資料集比例。
    - 如要根據篩選器來分割資料集，請指定下列項目：
      - <var translate="no">TRAINING_FILTER</var>：篩選資料集，取得要用來訓練模型的資料項目。
      - <var translate="no">VALIDATION_FILTER</var>：篩選資料集，取得要用來驗證模型的資料項目。
      - <var translate="no">TEST_FILTER</var>：篩選資料集，取得要用來評估模型的資料項目。
    - 如要使用預先定義的分割方式，請指定下列項目：
      - <var translate="no">PREDEFINED_SPLIT_KEY</var>：要用來分割資料集的資料欄名稱。此資料欄可接受的值包括 \`training\`、\`validation\` 與 \`test\`。
    - 如要根據資料項目上的時間戳記來分割資料集，請指定下列項目：
      - <var translate="no">TIMESTAMP_TRAINING_FRACTION</var>：要用來訓練模型的資料集比例。
      - <var translate="no">TIMESTAMP_VALIDATION_FRACTION</var>：要用來驗證模型的資料集比例。
      - <var translate="no">TIMESTAMP_TEST_FRACTION</var>：要用來評估模型的資料集比例。
      - <var translate="no">TIMESTAMP_SPLIT_KEY</var>：要用來分割資料集的時間戳記資料欄名稱。
  - <var translate="no">OUTPUT_URI_PREFIX</var>：Agent Platform 在將訓練資料集分割為訓練集、驗證集與測試集之後，匯出訓練資料集的 Cloud Storage 位置。
- 定義自訂訓練工作：
  - <var translate="no">MACHINE_TYPE</var>：機器類型。請參閱[可用的訓練機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)。
  - <var translate="no">ACCELERATOR_TYPE</var>：（選用）要附加至每次試驗的加速器類型。
  - <var translate="no">ACCELERATOR_COUNT</var>：（選用）要附加至每次試驗的加速器數量。
  - <var translate="no">REPLICA_COUNT</var>：每次試驗要使用的工作站副本數量。
  - 如果訓練應用程式在自訂容器中執行，請指定下列項目：
    - <var translate="no">CUSTOM_CONTAINER_IMAGE_URI</var>：要在每個工作站副本上執行的 Artifact Registry 或 Docker Hub 容器映像檔 URI。
    - <var translate="no">CUSTOM_CONTAINER_COMMAND</var>：（選用）容器啟動時要叫用的指令。這個指令會覆寫容器的預設進入點。
    - <var translate="no">CUSTOM_CONTAINER_ARGS</var>：（選用）啟動容器時要傳遞的引數。所有引數合併後的長度上限為 100,000 個字元。
  - 如果訓練應用程式是 Python 套件，在預先建置容器中執行，請指定下列項目：
    - <var translate="no">PYTHON_PACKAGE_EXECUTOR_IMAGE_URI</var>：執行所提供 Python 套件的容器映像檔 URI。請參閱[可用的預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)。
    - <var translate="no">PYTHON_PACKAGE_URIS</var>：Python 套件檔案的 Cloud Storage 位置，這些檔案是訓練程式及其相依套件。套件 URI 的數量上限為 100。
    - <var translate="no">PYTHON_MODULE</var>：安裝套件後要執行的 Python 模組名稱。
    - <var translate="no">PYTHON_PACKAGE_ARGS</var>：（選用）要傳遞給 Python 模組的命令列引數。所有引數合併後的長度上限為 100,000 個字元。
  - <var translate="no">TIMEOUT</var>：（選用）工作的最長執行時間。
- <var translate="no">MODEL_NAME</var>：由 TrainingPipeline 上傳（建立）的模型的顯示名稱。
- <var translate="no">MODEL_DESCRIPTION</var>：模型的說明。
- <var translate="no">IMAGE_URI</var>：要用於執行預測的容器映像檔 URI。例如 `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-1:latest`。請使用[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)或[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)。
- <var translate="no">modelToUpload.labels</var>：任何一組用來整理模型的鍵/值組合。例如：
  - "env": "prod"
  - "tier": "backend"
- 指定您想套用至此訓練管道的任何標籤的 <var translate="no">LABEL_NAME</var> 與 <var translate="no">LABEL_VALUE</var>。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines
```


要求 JSON 主體：

```
{
  "displayName": "TRAINING_PIPELINE_NAME",
  "inputDataConfig": {
    "datasetId": DATASET_ID,
    "annotationsFilter": ANNOTATIONS_FILTER,
    "annotationSchemaUri": ANNOTATION_SCHEMA_URI,

    // Union field split can be only one of the following:
    "fractionSplit": {
      "trainingFraction": TRAINING_FRACTION,
      "validationFraction": VALIDATION_FRACTION,
      "testFraction": TEST_FRACTION
    },
    "filterSplit": {
      "trainingFilter": TRAINING_FILTER,
      "validationFilter": VALIDATION_FILTER,
      "testFilter": TEST_FILTER
    },
    "predefinedSplit": {
      "key": PREDEFINED_SPLIT_KEY
    },
    "timestampSplit": {
      "trainingFraction": TIMESTAMP_TRAINING_FRACTION,
      "validationFraction": TIMESTAMP_VALIDATION_FRACTION,
      "testFraction": TIMESTAMP_TEST_FRACTION,
      "key": TIMESTAMP_SPLIT_KEY
    }
    // End of list of possible types for union field split.
    "gcsDestination": {
      "outputUriPrefix": OUTPUT_URI_PREFIX
    }
  },
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml",
  "trainingTaskInputs": {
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
      }
    }
  },
  "modelToUpload": {
    "displayName": "MODEL_NAME",
    "predictSchemata": {},
    "containerSpec": {
      "imageUri": "IMAGE_URI"
    }
  },
  "labels": {
    LABEL_NAME_1": LABEL_VALUE_1,
    LABEL_NAME_2": LABEL_VALUE_2
  }
}

```

如要傳送要求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **Note:** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，Cloud Shell 會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將要求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines"
```

#### PowerShell

> [!NOTE]
> **Note:** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將要求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines" | Select-Object -Expand Content
```

回應包含規格相關資訊，以及 <var translate="no">TRAININGPIPELINE_ID</var>。

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines/TRAININGPIPELINE_ID",
  "displayName": "TRAINING_PIPELINE_NAME",
  "input_data_config" {
    "dataset_id": "1234567891011121314"
    "gcs_destination" {
      "output_uri_prefix": "gs://BUCKET_NAME/data/20200915191342"
    }
    "annotation_schema_uri": "gs://google-cloud-aiplatform/schema/dataset/annotation/image_classification_1.0.0.yaml"
  },
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml",
  "trainingTaskInputs": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "n1-standard-4"
        },
        "replicaCount": "1",
        "pythonPackageSpec": {
          "executorImageUri": "us-docker.pkg.dev/vertex-ai/training/training-tf-cpu.2-1:latest",
          "packageUris": [
            "gs://BUCKET_NAME/training/hello-custom-training-1.0.tar.gz"
          ],
          "pythonModule": "trainer.task",
          "args": [
            "--model-dir=gs://BUCKET_NAME/output/"
          ]
        }
      }
    ]
  },
  "trainingTaskMetadata": {
    "backingCustomJob": "projects/PROJECT_ID/locations/LOCATION_ID/customJobs/CUSTOM_JOB_ID"
  },
  "modelToUpload": {
    "displayName": "MODEL_NAME",
    "predictSchemata": {},
    "containerSpec": {
      "imageUri": "us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-1:latest"
    }
  },
  "state": "PIPELINE_STATE_PENDING",
  "createTime": "2020-09-15T19:09:54.342080Z",
  "startTime": "2020-09-15T19:13:42.991045Z",
}
```

### Java


在試用此範例之前，請依照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定指示操作。


如需進一步資訊，請參閱 [Agent Platform Java API 參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
如需進一步資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.Model;
import com.google.cloud.aiplatform.v1.ModelContainerSpec;
import com.google.cloud.aiplatform.v1.PipelineServiceClient;
import com.google.cloud.aiplatform.v1.PipelineServiceSettings;
import com.google.cloud.aiplatform.v1.TrainingPipeline;
import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;

public class CreateTrainingPipelineCustomJobSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String displayName = "DISPLAY_NAME";
    String modelDisplayName = "MODEL_DISPLAY_NAME";
    String containerImageUri = "CONTAINER_IMAGE_URI";
    String baseOutputDirectoryPrefix = "BASE_OUTPUT_DIRECTORY_PREFIX";
    createTrainingPipelineCustomJobSample(
        project, displayName, modelDisplayName, containerImageUri, baseOutputDirectoryPrefix);
  }

  static void createTrainingPipelineCustomJobSample(
      String project,
      String displayName,
      String modelDisplayName,
      String containerImageUri,
      String baseOutputDirectoryPrefix)
      throws IOException {
    PipelineServiceSettings settings =
        PipelineServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (PipelineServiceClient client = PipelineServiceClient.create(settings)) {
      JsonObject jsonMachineSpec = new JsonObject();
      jsonMachineSpec.addProperty("machineType", "n1-standard-4");

      // A working docker image can be found at
      // gs://cloud-samples-data/ai-platform/mnist_tfrecord/custom_job
      // This sample image accepts a set of arguments including model_dir.
      JsonObject jsonContainerSpec = new JsonObject();
      jsonContainerSpec.addProperty("imageUri", containerImageUri);
      JsonArray jsonArgs = new JsonArray();
      jsonArgs.add("--model_dir=$(AIP_MODEL_DIR)");
      jsonContainerSpec.add("args", jsonArgs);

      JsonObject jsonJsonWorkerPoolSpec0 = new JsonObject();
      jsonJsonWorkerPoolSpec0.addProperty("replicaCount", 1);
      jsonJsonWorkerPoolSpec0.add("machineSpec", jsonMachineSpec);
      jsonJsonWorkerPoolSpec0.add("containerSpec", jsonContainerSpec);

      JsonArray jsonWorkerPoolSpecs = new JsonArray();
      jsonWorkerPoolSpecs.add(jsonJsonWorkerPoolSpec0);

      JsonObject jsonBaseOutputDirectory = new JsonObject();
      // The GCS location for outputs must be accessible by the project's AI Platform
      // service account.
      jsonBaseOutputDirectory.addProperty("output_uri_prefix", baseOutputDirectoryPrefix);

      JsonObject jsonTrainingTaskInputs = new JsonObject();
      jsonTrainingTaskInputs.add("workerPoolSpecs", jsonWorkerPoolSpecs);
      jsonTrainingTaskInputs.add("baseOutputDirectory", jsonBaseOutputDirectory);

      Value.Builder trainingTaskInputsBuilder = Value.newBuilder();
      JsonFormat.parser().merge(jsonTrainingTaskInputs.toString(), trainingTaskInputsBuilder);
      Value trainingTaskInputs = trainingTaskInputsBuilder.build();
      String trainingTaskDefinition =
          "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml";
      String imageUri = "gcr.io/cloud-aiplatform/prediction/tf-cpu.1-15:latest";
      ModelContainerSpec containerSpec =
          ModelContainerSpec.newBuilder().setImageUri(imageUri).build();
      Model modelToUpload =
          Model.newBuilder()
              .setDisplayName(modelDisplayName)
              .setContainerSpec(containerSpec)
              .build();
      TrainingPipeline trainingPipeline =
          TrainingPipeline.newBuilder()
              .setDisplayName(displayName)
              .setTrainingTaskDefinition(trainingTaskDefinition)
              .setTrainingTaskInputs(trainingTaskInputs)
              .setModelToUpload(modelToUpload)
              .build();
      LocationName parent = LocationName.of(project, location);
      TrainingPipeline response = client.createTrainingPipeline(parent, trainingPipeline);
      System.out.format("response: %s\n", response);
      System.out.format("Name: %s\n", response.getName());
    }
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需進一步資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

下列範例說明如何使用 [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries.md.txt) 建立無伺服器訓練管道。請選擇您計畫使用[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)或[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)進行訓練：

### 預先建置容器

當您使用 Agent Platform SDK for Python 建立訓練管道，並在預先建置容器中執行 Python 程式碼時，可以透過下列其中一種方式提供訓練程式碼：

- 指定 [Cloud Storage 中 Python 來源發行套件的 URI。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container)

  （即使不使用 Agent Platform SDK for Python 建立訓練管道，也可以使用這個選項。）
- 指定本機電腦上 Python 指令碼的路徑。在建立訓練管道之前，Agent Platform SDK for Python 會將指令碼封裝為來源發行版，並上傳至您選擇的 Cloud Storage 值區。

  （只有在使用 Agent Platform SDK for Python 時，才能使用這個選項。）

  <br />

如要查看每個選項的程式碼範例，請選取對應的分頁：

### 套件

下列範例使用 [`CustomPythonPackageTrainingJob` 類別](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob)。

```python
def create_training_pipeline_custom_package_job_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    python_package_gcs_uri: str,
    python_module_name: str,
    container_uri: str,
    model_serving_container_image_uri: str,
    dataset_id: Optional[str] = None,
    model_display_name: Optional[str] = None,
    args: Optional[List[Union[str, float, int]]] = None,
    replica_count: int = 1,
    machine_type: str = "n1-standard-4",
    accelerator_type: str = "ACCELERATOR_TYPE_UNSPECIFIED",
    accelerator_count: int = 0,
    training_fraction_split: float = 0.8,
    validation_fraction_split: float = 0.1,
    test_fraction_split: float = 0.1,
    sync: bool = True,
    tensorboard_resource_name: Optional[str] = None,
    service_account: Optional[str] = None,
):
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket)

    job = aiplatform.CustomPythonPackageTrainingJob(
        display_name=display_name,
        python_package_gcs_uri=python_package_gcs_uri,
        python_module_name=python_module_name,
        container_uri=container_uri,
        model_serving_container_image_uri=model_serving_container_image_uri,
    )

    # This example uses an ImageDataset, but you can use another type
    dataset = aiplatform.ImageDataset(dataset_id) if dataset_id else None

    model = job.run(
        dataset=dataset,
        model_display_name=model_display_name,
        args=args,
        replica_count=replica_count,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        training_fraction_split=training_fraction_split,
        validation_fraction_split=validation_fraction_split,
        test_fraction_split=test_fraction_split,
        sync=sync,
        tensorboard=tensorboard_resource_name,
        service_account=service_account,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    print(model.uri)
    return model

```

### 指令碼

下列範例使用 [`CustomTrainingJob` 類別](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob)。

```python
def create_training_pipeline_custom_job_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    script_path: str,
    container_uri: str,
    model_serving_container_image_uri: str,
    dataset_id: Optional[str] = None,
    model_display_name: Optional[str] = None,
    args: Optional[List[Union[str, float, int]]] = None,
    replica_count: int = 0,
    machine_type: str = "n1-standard-4",
    accelerator_type: str = "ACCELERATOR_TYPE_UNSPECIFIED",
    accelerator_count: int = 0,
    training_fraction_split: float = 0.8,
    validation_fraction_split: float = 0.1,
    test_fraction_split: float = 0.1,
    sync: bool = True,
    tensorboard_resource_name: Optional[str] = None,
    service_account: Optional[str] = None,
):
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket)

    job = aiplatform.CustomTrainingJob(
        display_name=display_name,
        script_path=script_path,
        container_uri=container_uri,
        model_serving_container_image_uri=model_serving_container_image_uri,
    )

    # This example uses an ImageDataset, but you can use another type
    dataset = aiplatform.ImageDataset(dataset_id) if dataset_id else None

    model = job.run(
        dataset=dataset,
        model_display_name=model_display_name,
        args=args,
        replica_count=replica_count,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        training_fraction_split=training_fraction_split,
        validation_fraction_split=validation_fraction_split,
        test_fraction_split=test_fraction_split,
        sync=sync,
        tensorboard=tensorboard_resource_name,
        service_account=service_account,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    print(model.uri)
    return model

```

### 自訂容器

下列範例使用 [`CustomContainerTrainingJob` 類別](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob)。

```python
def create_training_pipeline_custom_container_job_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    container_uri: str,
    model_serving_container_image_uri: str,
    dataset_id: Optional[str] = None,
    model_display_name: Optional[str] = None,
    args: Optional[List[Union[str, float, int]]] = None,
    replica_count: int = 1,
    machine_type: str = "n1-standard-4",
    accelerator_type: str = "ACCELERATOR_TYPE_UNSPECIFIED",
    accelerator_count: int = 0,
    training_fraction_split: float = 0.8,
    validation_fraction_split: float = 0.1,
    test_fraction_split: float = 0.1,
    sync: bool = True,
    tensorboard_resource_name: Optional[str] = None,
    service_account: Optional[str] = None,
):
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket)

    job = aiplatform.CustomContainerTrainingJob(
        display_name=display_name,
        container_uri=container_uri,
        model_serving_container_image_uri=model_serving_container_image_uri,
    )

    # This example uses an ImageDataset, but you can use another type
    dataset = aiplatform.ImageDataset(dataset_id) if dataset_id else None

    model = job.run(
        dataset=dataset,
        model_display_name=model_display_name,
        args=args,
        replica_count=replica_count,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        training_fraction_split=training_fraction_split,
        validation_fraction_split=validation_fraction_split,
        test_fraction_split=test_fraction_split,
        sync=sync,
        tensorboard=tensorboard_resource_name,
        service_account=service_account,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    print(model.uri)
    return model

```

<br />

## 超參數調校工作與模型上傳

這個訓練管道會將超參數調校工作封裝起來，並加入一個方便的步驟，讓您在訓練後更輕鬆地將模型部署至 Agent Platform。這個訓練管道主要做兩件事：

1. 訓練管道會建立「超參數調校工作」資源。超參數調校工作會建立多個試驗。對於每次試驗，自訂工作會使用您指定的運算資源與超參數來執行訓練應用程式。

2. 超參數調校工作完成後，訓練管道會在您為 Cloud Storage 值區指定的輸出目錄（[`baseOutputDirectory`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#FIELDS.base_output_directory)）中，尋找最佳試驗的模型構件。訓練管道會使用這些構件來建立「模型」資源，為您後續進行[模型部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)做好準備。

對於這個訓練管道，您必須指定 [`baseOutputDirectory`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#FIELDS.base_output_directory)，Agent Platform 會在此處搜尋最佳試驗的模型構件。

[超參數調校工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt)有其他需要設定的設定。進一步瞭解 [`HyperparameterTuningJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs.md.txt) 的設定。

### REST

使用下列程式碼範例，透過 [`trainingPipeline` 資源的 `create` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines/create.md.txt)建立訓練管道。


在使用任何要求資料之前，請先替換下列項目：

- <var translate="no">LOCATION_ID</var>：您的專案區域。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">TRAINING_PIPELINE_NAME</var>：必要項目。trainingPipeline 的顯示名稱。
- 如果訓練應用程式使用 Agent Platform 資料集，請指定下列項目：
  - <var translate="no">DATASET_ID</var>：資料集的 ID。
  - <var translate="no">ANNOTATIONS_FILTER</var>：依您指定的註解篩選資料集。
  - <var translate="no">ANNOTATION_SCHEMA_URI</var>：依指定的註解結構定義 URI 篩選資料集。
  - 使用下列其中一種選項，指定如何將資料項目分割為訓練集、驗證集與測試集。
    - 如要根據定義各集合大小的比例來分割資料集，請指定下列項目：
      - <var translate="no">TRAINING_FRACTION</var>：要用來訓練模型的資料集比例。
      - <var translate="no">VALIDATION_FRACTION</var>：要用來驗證模型的資料集比例。
      - <var translate="no">TEST_FRACTION</var>：要用來評估模型的資料集比例。
    - 如要根據篩選器來分割資料集，請指定下列項目：
      - <var translate="no">TRAINING_FILTER</var>：篩選資料集，取得要用來訓練模型的資料項目。
      - <var translate="no">VALIDATION_FILTER</var>：篩選資料集，取得要用來驗證模型的資料項目。
      - <var translate="no">TEST_FILTER</var>：篩選資料集，取得要用來評估模型的資料項目。
    - 如要使用預先定義的分割方式，請指定下列項目：
      - <var translate="no">PREDEFINED_SPLIT_KEY</var>：要用來分割資料集的資料欄名稱。此資料欄可接受的值包括 \`training\`、\`validation\` 與 \`test\`。
    - 如要根據資料項目上的時間戳記來分割資料集，請指定下列項目：
      - <var translate="no">TIMESTAMP_TRAINING_FRACTION</var>：要用來訓練模型的資料集比例。
      - <var translate="no">TIMESTAMP_VALIDATION_FRACTION</var>：要用來驗證模型的資料集比例。
      - <var translate="no">TIMESTAMP_TEST_FRACTION</var>：要用來評估模型的資料集比例。
      - <var translate="no">TIMESTAMP_SPLIT_KEY</var>：要用來分割資料集的時間戳記資料欄名稱。
  - <var translate="no">OUTPUT_URI_PREFIX</var>：Agent Platform 在將訓練資料集分割為訓練集、驗證集與測試集之後，匯出訓練資料集的 Cloud Storage 位置。
- 指定超參數調校工作：
  - 指定指標：
    - <var translate="no">METRIC_ID</var>：這個指標的名稱。
    - <var translate="no">METRIC_GOAL</var>：這個指標的目標。可以是 `MAXIMIZE` 或 `MINIMIZE`。
  - 指定超參數：
    - <var translate="no">PARAMETER_ID</var>：這個超參數的名稱。
    - <var translate="no">PARAMETER_SCALE</var>：（選用）參數的縮放方式。對於 CATEGORICAL 參數，請保持未設定。可以是 `UNIT_LINEAR_SCALE`、`UNIT_LOG_SCALE`、`UNIT_REVERSE_LOG_SCALE` 或 `SCALE_TYPE_UNSPECIFIED`
    - 如果這個超參數的類型為 DOUBLE，請指定此超參數的最小值 (<var translate="no">DOUBLE_MIN_VALUE</var>) 與最大值 (<var translate="no">DOUBLE_MAX_VALUE</var>)。
    - 如果這個超參數的類型為 INTEGER，請指定此超參數的最小值 (<var translate="no">INTEGER_MIN_VALUE</var>) 與最大值 (<var translate="no">INTEGER_MAX_VALUE</var>)。
    - 如果這個超參數的類型為 CATEGORICAL，請將可接受的值 (<var translate="no">CATEGORICAL_VALUES</var>) 指定為字串陣列。
    - 如果這個超參數的類型為 DISCRETE，請將可接受的值 (<var translate="no">DISCRETE_VALUES</var>) 指定為數字陣列。
  - <var translate="no">ALGORITHM</var>：（選用）此超參數調校工作中要使用的搜尋演算法。可以是 `ALGORITHM_UNSPECIFIED`、`GRID_SEARCH` 或 `RANDOM_SEARCH`。
  - <var translate="no">MAX_TRIAL_COUNT</var>：此工作中要執行的試驗數量上限。
  - <var translate="no">PARALLEL_TRIAL_COUNT</var>：可平行執行的試驗數量上限。
  - <var translate="no">MAX_FAILED_TRIAL_COUNT</var>：超參數調校工作失敗前可失敗的工作數量。
  - 定義試驗自訂訓練工作：
    - <var translate="no">MACHINE_TYPE</var>：機器類型。請參閱[可用的訓練機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)。
    - <var translate="no">ACCELERATOR_TYPE</var>：（選用）要附加至每次試驗的加速器類型。
    - <var translate="no">ACCELERATOR_COUNT</var>：（選用）要附加至每次試驗的加速器數量。
    - <var translate="no">REPLICA_COUNT</var>：每次試驗要使用的工作站副本數量。
    - 如果訓練應用程式在自訂容器中執行，請指定下列項目：
      - <var translate="no">CUSTOM_CONTAINER_IMAGE_URI</var>：要在每個工作站副本上執行的 Artifact Registry 或 Docker Hub 容器映像檔 URI。
      - <var translate="no">CUSTOM_CONTAINER_COMMAND</var>：（選用）容器啟動時要叫用的指令。這個指令會覆寫容器的預設進入點。
      - <var translate="no">CUSTOM_CONTAINER_ARGS</var>：（選用）啟動容器時要傳遞的引數。
    - 如果訓練應用程式是 Python 套件，在預先建置容器中執行，請指定下列項目：
      - <var translate="no">PYTHON_PACKAGE_EXECUTOR_IMAGE_URI</var>：執行所提供 Python 套件的容器映像檔 URI。請參閱[可用的預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)。
      - <var translate="no">PYTHON_PACKAGE_URIS</var>：Python 套件檔案的 Cloud Storage 位置，這些檔案是訓練程式及其相依套件。套件 URI 的數量上限為 100。
      - <var translate="no">PYTHON_MODULE</var>：安裝套件後要執行的 Python 模組名稱。
      - <var translate="no">PYTHON_PACKAGE_ARGS</var>：（選用）要傳遞給 Python 模組的命令列引數。
  - 瞭解[工作排程選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#Scheduling)。
  - <var translate="no">TIMEOUT</var>：（選用）每次試驗的最長執行時間。
  - 指定您想套用至此超參數調校工作的任何標籤的 <var translate="no">LABEL_NAME</var> 與 <var translate="no">LABEL_VALUE</var>。
- <var translate="no">MODEL_NAME</var>：由 TrainingPipeline 上傳（建立）的模型的顯示名稱。
- <var translate="no">MODEL_DESCRIPTION</var>：選用。模型的說明。
- <var translate="no">PREDICTION_IMAGE_URI</var>：必要項目。請指定下列兩種選項之一：
  - 要用於預測的[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers)的映像檔 URI，例如 "tf2-cpu.2-1:latest"。
  - 您自己的要用於預測的[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container)的映像檔 URI。
- <var translate="no">modelToUpload.labels</var>：選用。任何一組用來整理模型的鍵/值組合。例如：
  - "env": "prod"
  - "tier": "backend"
- 指定您想套用至此訓練管道的任何標籤的 <var translate="no">LABEL_NAME</var> 與 <var translate="no">LABEL_VALUE</var>。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines
```


要求 JSON 主體：

```
{
  "displayName": "TRAINING_PIPELINE_NAME",
  "inputDataConfig": {
    "datasetId": DATASET_ID,
    "annotationsFilter": ANNOTATIONS_FILTER,
    "annotationSchemaUri": ANNOTATION_SCHEMA_URI,

    // Union field split can be only one of the following:
    "fractionSplit": {
      "trainingFraction": TRAINING_FRACTION,
      "validationFraction": VALIDATION_FRACTION,
      "testFraction": TEST_FRACTION
    },
    "filterSplit": {
      "trainingFilter": TRAINING_FILTER,
      "validationFilter": VALIDATION_FILTER,
      "testFilter": TEST_FILTER
    },
    "predefinedSplit": {
      "key": PREDEFINED_SPLIT_KEY
    },
    "timestampSplit": {
      "trainingFraction": TIMESTAMP_TRAINING_FRACTION,
      "validationFraction": TIMESTAMP_VALIDATION_FRACTION,
      "testFraction": TIMESTAMP_TEST_FRACTION,
      "key": TIMESTAMP_SPLIT_KEY
    }
    // End of list of possible types for union field split.
    "gcsDestination": {
      "outputUriPrefix": OUTPUT_URI_PREFIX
    }
  },
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/hyperparameter_tuning_task_1.0.0.yaml",
  "trainingTaskInputs": {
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
      }
    },
    "labels": {
      LABEL_NAME_1": LABEL_VALUE_1,
      LABEL_NAME_2": LABEL_VALUE_2
    }
  },
  "modelToUpload": {
    "displayName": "MODEL_NAME",
    "description": "MODEL_DESCRIPTION",
    "predictSchemata": {},
    "containerSpec": {
      "imageUri": "PREDICTION_IMAGE_URI"
    }
  },
  "labels": {
    LABEL_NAME_1": LABEL_VALUE_1,
    LABEL_NAME_2": LABEL_VALUE_2
  }
}

```

如要傳送要求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **Note:** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，Cloud Shell 會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將要求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines"
```

#### PowerShell

> [!NOTE]
> **Note:** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將要求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines" | Select-Object -Expand Content
```

回應包含規格相關資訊，以及 <var translate="no">TRAININGPIPELINE_ID</var>。

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/trainingPipelines/TRAININGPIPELINE_ID",
  "displayName": "TRAINING_PIPELINE_NAME",
  "input_data_config" {
    "dataset_id": "1234567891011121314"
    "gcs_destination" {
      "output_uri_prefix": "gs://BUCKET_NAME/data/20200915191342"
    }
    "annotation_schema_uri": "gs://google-cloud-aiplatform/schema/dataset/annotation/image_classification_1.0.0.yaml"
  },
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml",
  "trainingTaskInputs": {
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
  },
  "state": "PIPELINE_STATE_PENDING",
  "createTime": "2020-09-15T19:09:54.342080Z",
  "startTime": "2020-09-15T19:13:42.991045Z",
}
```

<br />

## 監控訓練

如要查看訓練記錄，請執行下列操作：

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Training** 頁面。

   [前往 Training 頁面](https://console.cloud.google.com/agent-platform/training-pipelines)
2. 按一下工作名稱，前往自訂工作頁面。

3. 按一下 **View logs**。

您也可以[使用互動式 Shell](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/monitor-debug-interactive-shell)，在訓練管道執行期間檢查訓練容器。

## 查看訓練好的模型

無伺服器訓練管道完成後，您可以在 Google Cloud 主控台的 Agent Platform 區段中，於 **Models** 頁面找到訓練好的模型。

[前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)

## 後續步驟

- 瞭解如何使用 [Cloud Profiler](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler.md.txt) 找出訓練效能瓶頸，以更快、更便宜的方式訓練模型。
- [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)。
- 建立[超參數調校工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt)。
- 瞭解如何[根據資源可用性排程無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/schedule-jobs-dws.md.txt)。
