---
title: "建立自訂工作"
original_title: "Create a Custom Job"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job"
lastmod: "2026-11-20T00:25:16+00:00"
---

無伺服器訓練工作（Agent Platform API 中的 `CustomJob` 資源）是在 Gemini Enterprise Agent Platform 中執行自訂機器學習 (ML) 訓練程式碼的基本方式。

## 提交工作之前

在 Agent Platform 中建立 `CustomJob` 之前，您必須先建立 Python 訓練應用程式或自訂容器映像檔，以定義要在 Agent Platform 上執行的訓練程式碼與相依性。

建議您使用 Google Cloud CLI 的「自動封裝」功能，詳見[本指南稍後的章節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#create)，使用單一指令從本機電腦上的程式碼建立 Docker 容器映像檔、將此容器映像檔推送至 Artifact Registry，並建立 `CustomJob`。

否則，您必須手動建立 [Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)或[自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)。

如果您不確定該選擇哪種選項，請參閱[訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt)以瞭解詳情。

## 自訂工作包含的內容

建立「自訂工作」時，您需要指定 Agent Platform 執行訓練程式碼所需的設定，包括：

- 一個用於單節點訓練的工作站區 ([`WorkerPoolSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#workerpoolspec))，或用於分散式訓練的多個工作站區
- 用於設定工作排程的選用設定 ([`Scheduling`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#scheduling))、[為訓練程式碼設定特定環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#environment-variables)、[使用自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account)，以及[使用 VPC Network Peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)

在工作站區中，您可以指定下列設定：

- [機器類型與加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)
- [工作站區執行之訓練程式碼類型的設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings)：Python 訓練應用程式 ([`PythonPackageSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#pythonpackagespec)) 或自訂容器 ([`ContainerSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#containerspec))

您也可以將自訂工作設定為在 上執行，而不是在工作啟動期間建立新的運算資源。如要進一步瞭解持續性資源，請參閱[持續性資源總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-overview.md.txt)。

## 設定分散式訓練

您可以指定多個工作站區，將 `CustomJob` 設定為分散式訓練。

本頁大多數範例顯示的是使用一個工作站區的單一副本訓練工作。如要修改為分散式訓練：

- 使用第一個工作站區設定主要副本，並將副本計數設為 1。
- [新增更多工作站區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt#additional-worker-pools)，以設定工作站副本、參數伺服器副本或評估器副本，前提是您的機器學習框架支援這些額外的叢集工作以進行分散式訓練。

進一步瞭解[如何使用分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)。

## 建立 `CustomJob`

如要建立 ，請依照下列其中一個分頁中的指示操作，視您想使用的工具而定。如果您使用 gcloud CLI，可以使用單一指令將本機電腦上的訓練程式碼自動封裝為 Docker 容器映像檔、將容器映像檔推送至 Artifact Registry，並建立 `CustomJob`。其他選項假設您已[建立 Python 訓練應用程式或自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#before)。

### gcloud

下列範例使用 [`gcloud ai custom-jobs create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create)。

如果訓練程式碼位於本機電腦上，建議您遵循[使用自動封裝](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#autopackaging)一節。或者，如果您已[建立 Python 訓練應用程式或自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#before)，請直接跳至[不使用自動封裝](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#without-autopackaging)一節。

### 使用自動封裝

如果訓練程式碼位於本機電腦上，您可以使用單一指令執行下列操作：

- 根據您的程式碼建置自訂 Docker 映像檔。
- 將映像檔推送至 Artifact Registry。
- 根據該映像檔啟動 `CustomJob`。

結果類似於使用任何其他自訂容器建立 `CustomJob`；如果方便您的流程，您可以使用這個版本的指令。

#### 開始之前

由於這個版本的指令會建置並推送 Docker 映像檔，您必須在本機電腦上執行下列設定：

1. [安裝 Docker Engine。](https://docs.docker.com/engine/install/)

2. 如果您使用 Linux，請[設定 Docker，讓您無須使用 `sudo` 也能執行 Docker](https://docs.docker.com/engine/install/linux-postinstall/#manage-docker-as-a-non-root-user)。

3.


   啟用 Artifact Registry API（如果尚未啟用）。


   **啟用 API 所需的角色**


   如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您建立了專案，那麼您可能已透過 Owner 角色 (`roles/owner`) 擁有這項權限。否則，您可以透過 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=artifactregistry.googleapis.com)

   <br />

4. [為 Docker 設定驗證](https://docs.cloud.google.com/artifact-registry/docs/docker/store-docker-container-images.md.txt#auth)，以便將 Docker 映像檔推送至 Artifact Registry：

   ```bash
   gcloud auth configure-docker
   ```

#### 建置並推送 Docker 映像檔，然後建立 `CustomJob`

下列指令會根據預先建置的訓練容器映像檔與本機 Python 程式碼建置 Docker 映像檔、將映像檔推送至 Artifact Registry，並建立 `CustomJob`。

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,local-package-path=WORKING_DIRECTORY,script=SCRIPT_PATH
```

請替換下列項目：

-
  <var translate="no">LOCATION</var>：容器或 Python 套件將執行的區域。

-
  <var translate="no">JOB_NAME</var>：必要項目。`CustomJob` 的顯示名稱。

-
  <var translate="no">MACHINE_TYPE</var>：機器類型。請參閱[可用的訓練機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute)。

-
  <var translate="no">REPLICA_COUNT</var>：要使用的工作站副本數量。在大多數情況下，請將此項目設為 `1`，用於您的[第一個工作站區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#configure_distributed_training)。

-
  <var translate="no">EXECUTOR_IMAGE_URI</var>：執行所提供程式碼的容器映像檔 URI。請參閱[可用的預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)。

  這個映像檔會作為您使用此指令建置的新 Docker 映像檔的基底映像檔。
- <var translate="no">WORKING_DIRECTORY</var>：本機檔案系統中包含執行訓練程式碼之進入點指令碼的目錄（請參閱下列清單項目）。

  您可以使用指令碼的父目錄或更高層級的目錄。如果想指定完整限定的 Python 模組名稱（請參閱下列清單項目），您可能會想使用更高層級的目錄。如果目錄中包含 `requirements.txt` 或 `setup.py` 檔案，您也可能會想使用更高層級的目錄。如要瞭解詳情，請參閱[安裝相依性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#install-dependencies)。

  請注意，即使您指定更高層級的目錄，此指令也只會將進入點指令碼的父目錄複製到 Docker 映像檔中。
-
  <var translate="no">SCRIPT_PATH</var>：本機檔案系統中、相對於 <var translate="no">WORKING_DIRECTORY</var> 的路徑，指向作為訓練程式碼進入點的指令碼。這可以是 Python 指令碼（以 `.py` 結尾）或 Bash 指令碼。


  例如，如果您想執行 `/hello-world/trainer/task.py`，而 <var translate="no">WORKING_DIRECTORY</var> 是 `/hello-world`，則請為此值使用 `trainer/task.py`。

  ##### 使用 `python-module` 取代 `script`

  您可以選擇將 `script=SCRIPT_PATH` 替換為 `python-module=PYTHON_MODULE`，以指定 <var translate="no">WORKING_DIRECTORY</var> 中某個 Python 模組的名稱，作為訓練的進入點。例如，您可以指定 `python-module=trainer.task`，而非 `script=trainer/task.py`。


  在這種情況下，產生的 Docker 容器會[將您的程式碼載入為模組](https://docs.python.org/3/using/cmdline.html#cmdoption-m)，而非作為指令碼。如果進入點指令碼會匯入 <var translate="no">WORKING_DIRECTORY</var> 中的其他 Python 模組，您可能想使用這個選項。

#### 安裝相依性

使用自動封裝時，您可以透過與使用 gcloud CLI 的 `local-run` 指令時相同的方式，在容器中安裝 Python 相依性。如要瞭解安裝 Python 相依性的各種方式，請參閱 `local-run` 指令指南中的[安裝相依性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containerize-run-code-local.md.txt#dependencies)一節。

指定相依性的語法在使用自動封裝時，與使用 `local-run` 指令時略有不同。您必須使用 `--worker-pool-spec` 旗標值中的選項來指定相依性，而不是使用命令列旗標。此外，這些選項「內」的值必須以分號分隔，而不是逗號。具體來說，語法如下：

- 請使用 `--worker-pool-spec` 旗標值中的 `local-package-path` 選項，而非 `local-run` 指令的 `--local-package-path` 旗標。如果您使用此選項指定的工作目錄包含 `requirements.txt` 或 `setup.py` 檔案，自動封裝會根據此檔案安裝相依性。

  前面的範例示範了這種語法。
- （選用）請使用 `--worker-pool-spec` 旗標值中的 `requirements` 選項，而非 `--requirements` 旗標。請使用分號分隔 PyPI 相依性，而非逗號。

- （選用）請使用 `--worker-pool-spec` 旗標值中的 `extra-packages` 選項，而非 `--extra-packages` 旗標。請使用分號分隔本機相依性，而非逗號。

- （選用）請使用 `--worker-pool-spec` 旗標值中的 `extra-dirs` 選項，而非 `--extra-dirs` 旗標。請使用分號分隔目錄路徑，而非逗號。

下列範例顯示如何使用所有選用技巧來安裝相依性。（您可以指定其中任何子集。）為示範分號語法，此範例為每個選項指定了兩個值。為縮短範例長度，其他 `--worker-pool-spec` 選項以 `[...]` 取代。

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=[...],requirements=PYPI_DEP_1;PYPI_DEP_2,extra-packages=LOCAL_DEP_1;LOCAL_DEP_2,extra-dirs=EXTRA_DIR_1;EXTRA_DIR_2
```

如要瞭解這些預留位置的適當值，請參閱 `local-run` 指令指南中的「安裝相依性」。

### 不使用自動封裝

如果您不使用自動封裝，可以使用類似下列其中一個指令來建立 `CustomJob`。視您是否已[建立 Python 訓練應用程式或自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#before)而定，請選擇下列其中一個分頁：

### Python 訓練應用程式

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --python-package-uris=PYTHON_PACKAGE_URIS \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,python-module=PYTHON_MODULE
```

請替換下列項目：

- <var translate="no">LOCATION</var>：容器或 Python 套件將執行的區域。
- <var translate="no">JOB_NAME</var>：必要項目。`CustomJob` 的顯示名稱。
- <var translate="no">PYTHON_PACKAGE_URIS</var>：以逗號分隔的 Cloud Storage URI 清單，指定作為訓練程式及其相依套件的 Python 套件檔案。套件 URI 的數量上限為 100。
- <var translate="no">MACHINE_TYPE</var>：機器類型。請參閱[可用的訓練機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute)。
- <var translate="no">REPLICA_COUNT</var>：要使用的工作站副本數量。在大多數情況下，請將此項目設為 `1`，用於您的[第一個工作站區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#configure_distributed_training)。
- <var translate="no">EXECUTOR_IMAGE_URI</var>：執行所提供程式碼的容器映像檔 URI。請參閱[可用的預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)。
- <var translate="no">PYTHON_MODULE</var>：安裝套件後要執行的 Python 模組名稱。

### 自訂容器映像檔

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI
```

請替換下列項目：

- <var translate="no">LOCATION</var>：容器或 Python 套件將執行的區域。
- <var translate="no">JOB_NAME</var>：必要項目。`CustomJob` 的顯示名稱。
- <var translate="no">MACHINE_TYPE</var>：機器類型。請參閱[可用的訓練機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute)。
- <var translate="no">REPLICA_COUNT</var>：要使用的工作站副本數量。在大多數情況下，請將此項目設為 `1`，用於您的[第一個工作站區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#configure_distributed_training)。
- <var translate="no">CUSTOM_CONTAINER_IMAGE_URI</var>：要在每個工作站副本上執行的 Artifact Registry 或 Docker Hub 容器映像檔 URI。

### 分散式訓練

如要執行[分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings.md.txt)，您可以將工作設定為使用多個副本。例如，使用 Google Cloud CLI 時，您可以多次指定 `--worker-pool-spec` 旗標。

如果您使用自動封裝，則只能在第一個工作站區中指定 `local-package-path`、`script` 以及與自動封裝相關的其他選項。請省略後續工作站區中與訓練程式碼相關的欄位，這些工作站區都會使用自動封裝建置的同一個訓練容器。

例如，下列指令將先前的自動封裝範例調整為使用第二個工作站區：

    gcloud ai custom-jobs create \
      --region=LOCATION \
      --display-name=JOB_NAME \
      --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,local-package-path=WORKING_DIRECTORY,script=SCRIPT_PATH \
      --worker-pool-spec=machine-type=SECOND_POOL_MACHINE_TYPE,replica-count=SECOND_POOL_REPLICA_COUNT

如果您不使用自動封裝，請完整且獨立地指定每個工作站區；不要省略任何欄位。

下列指令將先前的範例調整為使用第二個工作站區：

### Python 訓練應用程式

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --python-package-uris=PYTHON_PACKAGE_URIS \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=EXECUTOR_IMAGE_URI,python-module=PYTHON_MODULE \
  --worker-pool-spec=machine-type=SECOND_POOL_MACHINE_TYPE,replica-count=SECOND_POOL_REPLICA_COUNT,executor-image-uri=SECOND_POOL_EXECUTOR_IMAGE_URI,python-module=SECOND_POOL_PYTHON_MODULE
```

> [!NOTE]
> **Note:** 在這種情況下，每個工作站區都使用相同的 Python 套件 URI。

### 自訂容器映像檔

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI \
  --worker-pool-spec=machine-type=SECOND_POOL_MACHINE_TYPE,replica-count=SECOND_POOL_REPLICA_COUNT,container-image-uri=SECOND_POOL_CUSTOM_CONTAINER_IMAGE_URI
```

### 進階設定

如果您想指定前面範例中沒有的設定選項，可以使用 `--config` 旗標，指定本機環境中包含 [`CustomJobSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt) 欄位的 `config.yaml` 檔案路徑。例如：

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --config=config.yaml
```

請參閱 [`config.yaml` 檔案範例](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create#--config)。

### 主控台

在 Google Cloud 主控台中，您無法直接建立 `CustomJob` 資源。不過，您可以建立會建立 `CustomJob` 的 `TrainingPipeline` 資源。

下列指示說明如何建立一個會建立 `CustomJob` 且不做其他事的 `TrainingPipeline`。如果您想使用 `TrainingPipeline` 的其他功能，例如使用受管理資料集進行訓練，或在訓練結束時建立 `Model` 資源，請參閱[建立訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)。

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Training pipelines** 頁面。

   [前往 Training pipelines](https://console.cloud.google.com/agent-platform/training/training-pipelines)
2. 按一下 **Create**，開啟 **Train new model** 窗格。

3. 在 **Training method** 步驟中，指定下列設定：

   1. 在 **Dataset** 下拉式清單中，選取 **No managed dataset**。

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

   3. 在 **Model output directory** 欄位中，您可以指定您有權存取之值區中某個目錄的 Cloud Storage URI。該目錄尚不存在也沒關係。

      這個值會透過 [`baseOutputDirectory` API 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#FIELDS.base_output_directory)傳遞給 Agent Platform，該欄位會設定[訓練應用程式在執行時可以存取的數個環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#environment-variables)。

      <br />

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
8. 在 **Prediction container** 步驟中，選取 **No prediction container**。

9. 按一下 **Start training**，開始無伺服器訓練管道。

### REST


在使用任何要求資料之前，請先替換下列項目：

- <var translate="no">LOCATION</var>：容器或 Python 套件將執行的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var translate="no">JOB_NAME</var>：必要項目。`CustomJob` 的顯示名稱。
- 定義自訂訓練工作：
  - <var translate="no">MACHINE_TYPE</var>：機器類型。請參閱[可用的訓練機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute)。
  - <var translate="no">ACCELERATOR_TYPE</var>：（選用）要附加至工作的加速器類型。
  - <var translate="no">ACCELERATOR_COUNT</var>：（選用）要附加至工作的加速器數量。
  - <var translate="no">DISK_TYPE</var>：（選用）工作要使用的開機磁碟類型，`pd-standard`（預設值）或 `pd-ssd`。[進一步瞭解磁碟類型。](https://docs.cloud.google.com/compute/docs/disks.md.txt#disk-types)
  - <var translate="no">DISK_SIZE</var>：（選用）工作要使用的開機磁碟大小（以 GB 為單位）。預設值為 100。
  - <var translate="no">REPLICA_COUNT</var>：要使用的工作站副本數量。在大多數情況下，請將此項目設為 `1`，用於您的[第一個工作站區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#configure_distributed_training)。
  - 如果訓練應用程式在自訂容器中執行，請指定下列項目：
    - <var translate="no">CUSTOM_CONTAINER_IMAGE_URI</var>：要在每個工作站副本上執行的 Artifact Registry 或 Docker Hub 容器映像檔 URI。 /li\>
    - <var translate="no">CUSTOM_CONTAINER_COMMAND</var>：（選用）容器啟動時要叫用的指令。這個指令會覆寫容器的預設進入點。
    - <var translate="no">CUSTOM_CONTAINER_ARGS</var>：（選用）啟動容器時要傳遞的引數。
  - 如果訓練應用程式是 Python 套件，在預先建置容器中執行，請指定下列項目：
    - <var translate="no">EXECUTOR_IMAGE_URI</var>：執行所提供程式碼的容器映像檔 URI。請參閱[可用的預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)。
    - <var translate="no">PYTHON_PACKAGE_URIS</var>：以逗號分隔的 Cloud Storage URI 清單，指定作為訓練程式及其相依套件的 Python 套件檔案。套件 URI 的數量上限為 100。
    - <var translate="no">PYTHON_MODULE</var>：安裝套件後要執行的 Python 模組名稱。
    - <var translate="no">PYTHON_PACKAGE_ARGS</var>：（選用）要傳遞給 Python 模組的命令列引數。
  - 瞭解[工作排程選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#Scheduling)。
  - <var translate="no">TIMEOUT</var>：（選用）工作的最長執行時間。
- 指定您想套用至此自訂工作的任何標籤的 <var translate="no">LABEL_NAME</var> 與 <var translate="no">LABEL_VALUE</var>。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs
```


要求 JSON 主體：

```
{
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": MACHINE_TYPE,
          "acceleratorType": ACCELERATOR_TYPE,
          "acceleratorCount": ACCELERATOR_COUNT
        },
        "replicaCount": REPLICA_COUNT,
        "diskSpec": {
          "bootDiskType": DISK_TYPE,
          "bootDiskSizeGb": DISK_SIZE
        },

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
          "executorImageUri": EXECUTOR_IMAGE_URI,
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
      // Specify one workerPoolSpec for single replica training, or multiple workerPoolSpecs
      // for distributed training.
    ],
    "scheduling": {
      "timeout": TIMEOUT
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
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs" | Select-Object -Expand Content
```

回應包含規格相關資訊，以及 <var translate="no">JOB_ID</var>。

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID",
  "displayName": "JOB_NAME",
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
  "state": "JOB_STATE_PENDING",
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

import com.google.cloud.aiplatform.v1.AcceleratorType;
import com.google.cloud.aiplatform.v1.ContainerSpec;
import com.google.cloud.aiplatform.v1.CustomJob;
import com.google.cloud.aiplatform.v1.CustomJobSpec;
import com.google.cloud.aiplatform.v1.JobServiceClient;
import com.google.cloud.aiplatform.v1.JobServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.MachineSpec;
import com.google.cloud.aiplatform.v1.WorkerPoolSpec;
import java.io.IOException;

// Create a custom job to run machine learning training code in Vertex AI
public class CreateCustomJobSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String displayName = "DISPLAY_NAME";

    // Vertex AI runs your training application in a Docker container image. A Docker container
    // image is a self-contained software package that includes code and all dependencies. Learn
    // more about preparing your training application at
    // https://cloud.google.com/vertex-ai/docs/training/overview#prepare_your_training_application
    String containerImageUri = "CONTAINER_IMAGE_URI";
    createCustomJobSample(project, displayName, containerImageUri);
  }

  static void createCustomJobSample(String project, String displayName, String containerImageUri)
      throws IOException {
    JobServiceSettings settings =
        JobServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (JobServiceClient client = JobServiceClient.create(settings)) {
      MachineSpec machineSpec =
          MachineSpec.newBuilder()
              .setMachineType("n1-standard-4")
              .setAcceleratorType(AcceleratorType.NVIDIA_TESLA_T4)
              .setAcceleratorCount(1)
              .build();

      ContainerSpec containerSpec =
          ContainerSpec.newBuilder().setImageUri(containerImageUri).build();

      WorkerPoolSpec workerPoolSpec =
          WorkerPoolSpec.newBuilder()
              .setMachineSpec(machineSpec)
              .setReplicaCount(1)
              .setContainerSpec(containerSpec)
              .build();

      CustomJobSpec customJobSpecJobSpec =
          CustomJobSpec.newBuilder().addWorkerPoolSpecs(workerPoolSpec).build();

      CustomJob customJob =
          CustomJob.newBuilder()
              .setDisplayName(displayName)
              .setJobSpec(customJobSpecJobSpec)
              .build();
      LocationName parent = LocationName.of(project, location);
      CustomJob response = client.createCustomJob(parent, customJob);
      System.out.format("response: %s\n", response);
      System.out.format("Name: %s\n", response.getName());
    }
  }
}
```

### Node.js


在試用此範例之前，請依照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定指示操作。


如需進一步資訊，請參閱 [Agent Platform Node.js API 參考文件](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
如需進一步資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const customJobDisplayName = 'YOUR_CUSTOM_JOB_DISPLAY_NAME';
// const containerImageUri = 'YOUR_CONTAINER_IMAGE_URI';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Job Service Client library
const {JobServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const jobServiceClient = new JobServiceClient(clientOptions);

async function createCustomJob() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const customJob = {
    displayName: customJobDisplayName,
    jobSpec: {
      workerPoolSpecs: [
        {
          machineSpec: {
            machineType: 'n1-standard-4',
            acceleratorType: 'NVIDIA_TESLA_T4',
            acceleratorCount: 1,
          },
          replicaCount: 1,
          containerSpec: {
            imageUri: containerImageUri,
            command: [],
            args: [],
          },
        },
      ],
    },
  };
  const request = {parent, customJob};

  // Create custom job request
  const [response] = await jobServiceClient.createCustomJob(request);

  console.log('Create custom job response:\n', JSON.stringify(response));
}
createCustomJob();
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需進一步資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def create_custom_job_with_experiment_autologging_sample(
        project: str,
        location: str,
        staging_bucket: str,
        display_name: str,
        script_path: str,
        container_uri: str,
        service_account: str,
        experiment: str,
        experiment_run: Optional[str] = None,
    ) -> None:
        aiplatform.init(project=project, location=location, staging_bucket=staging_bucket, experiment=experiment)

        job = aiplatform.CustomJob.from_local_script(
            display_name=display_name,
            script_path=script_path,
            container_uri=container_uri,
            enable_autolog=True,
        )

        job.run(
            service_account=service_account,
            experiment=experiment,
            experiment_run=experiment_run,
        )

## 後續步驟

- 瞭解如何使用 [Cloud Profiler](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler.md.txt) 找出訓練效能瓶頸，以更快、更便宜的方式訓練模型。
- 請參閱[建立訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)，瞭解如何建立訓練管道，以便在 Gemini Enterprise Agent Platform 上執行無伺服器訓練應用程式。
- 瞭解如何[根據資源可用性排程無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/schedule-jobs-dws.md.txt)。
