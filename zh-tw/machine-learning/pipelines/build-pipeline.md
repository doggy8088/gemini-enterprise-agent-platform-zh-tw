---
title: "建立管線"
original_title: "Build Pipeline"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
> 如要進一步瞭解，請在下列其中一個環境中執行「Learn how to use control structures in a Kubeflow pipeline」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/control_flow_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fcontrol_flow_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/pipelines/control_flow_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/control_flow_kfp.ipynb)

Agent Platform Pipelines 可讓您以無伺服器方式協調機器學習 (ML)
工作流程。在 Agent Platform Pipelines 協調您的 ML 工作流程之前，您必須先將
工作流程描述為管線。ML 管線是以容器與 Google Cloud 服務為基礎、可攜且可擴充
的 ML 工作流程。

本指南說明如何開始建立 ML 管線。

## 應該使用哪個管線 SDK？

Agent Platform Pipelines 可以執行使用下列任一 SDK 建立的管線：

- Kubeflow Pipelines SDK v2.0 或更新版本

  > [!NOTE]
  > **注意：** 請安裝 Kubeflow Pipelines SDK v2，才能使用 Agent Platform Pipelines 文件提供的程式碼範例。

- TensorFlow Extended v0.30.0 或更新版本

如果您在處理 TB 級結構化資料或文字資料的 ML 工作流程中使用
TensorFlow，建議您使用 TFX 建立管線。

- 如要進一步瞭解如何建立 TFX 管線，請參閱
  [TFX 入門教學課程](https://www.tensorflow.org/tfx/tutorials#getting-started-tutorials)。
- 如要進一步瞭解如何使用 Agent Platform Pipelines 執行 TFX 管線，請參閱 [Google Cloud 上的
  TFX 教學課程](https://www.tensorflow.org/tfx/tutorials#tfx-on-google-cloud)。

對於其他使用情境，建議您使用 Kubeflow Pipelines SDK 建立管線。使用
Kubeflow Pipelines SDK 建立管線時，您可以建立自訂元件或重複使用
預先建立的元件 (例如 [Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt)) 來實作工作流程。
Google Cloud Pipeline Components 可讓您更輕鬆地在管線中使用 Gemini Enterprise Agent Platform 服務
(例如 AutoML)。

本指南說明如何使用 Kubeflow Pipelines SDK 建立管線。

## 開始之前

在建立及執行管線之前，請按照下列指示設定
Google Cloud 專案與開發環境。

1. 如要讓 Google Cloud 專案準備好執行 ML 管線，請按照
   [設定 Google Cloud 專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project)指南中的指示操作。

2. 安裝第 2 版或更新版本的 Kubeflow Pipelines SDK。

   ```bash
   pip install --upgrade "kfp>=2,<3"
   ```

> [!NOTE]
> **注意：** 如要升級至最新版 Kubeflow Pipelines SDK，請執行下列指令：
> `pip install kfp --upgrade`
> 如果有更新版本可用，執行這個指令會解除安裝 KFP 並安裝最新版本。

1. 如要在管線中使用 Gemini Enterprise Agent Platform Python 用戶端，請[安裝
   Gemini Enterprise Agent Platform 用戶端程式庫 v1.7 或更新版本](https://github.com/googleapis/python-aiplatform)。

2. 如要在管線中使用 Gemini Enterprise Agent Platform 服務，請[安裝
   Google Cloud SDK](https://github.com/kubeflow/pipelines/tree/master/components/google-cloud#installation)。

## 開始建立管線

如要在 Agent Platform Pipelines 上協調 ML 工作流程，您
必須先將工作流程描述為管線。下列範例
示範如何將 [Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt) 與 Gemini Enterprise Agent Platform 搭配使用，以建立
資料集、使用 AutoML 訓練模型，並部署訓練好的模型以進行
預測。

在執行下列程式碼範例之前，您必須先設定驗證。

### 如何設定驗證

如要設定驗證，您必須建立服務帳戶金鑰，並設定環境
變數，指向服務帳戶金鑰的路徑。

1.
   建立服務帳戶：

   1.
      在 Google Cloud 控制台中，前往「**建立服務帳戶**」頁面。


      [前往「建立服務帳戶」](https://console.cloud.google.com/projectselector/iam-admin/serviceaccounts/create?supportedpurview=project)
   2. 在「**服務帳戶名稱**」欄位中輸入名稱。
   3. 選用：在「**服務帳戶說明**」欄位中輸入說明。
   4. 按一下「**建立**」。
   5. 按一下「**選取角色**」欄位。在「**所有角色**」下方，選取「**Agent Platform User**」。

   > [!NOTE]
   > **注意**：您選取的角色可讓服務帳戶存取資源。您可以稍後使用 [Google Cloud 控制台](https://console.cloud.google.com/)查看及變更這些角色。詳情請參閱[Agent Platform 的存取權控管](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#predefined_roles)。

   6.
      按一下「**完成**」，建立服務帳戶。


      請勿關閉瀏覽器視窗。您會在下一個步驟中使用它。
2.
   建立用於驗證的服務帳戶金鑰：

   1. 在 Google Cloud 控制台中，按一下您建立的服務帳戶的電子郵件地址。
   2. 按一下「**金鑰**」。
   3. 按一下「**新增金鑰**」，然後按一下「**建立新的金鑰**」。
   4. 按一下「**建立**」。JSON 金鑰檔案會下載到您的電腦。
   5. 按一下「**關閉**」。
3. 授予新服務帳戶存取您用來執行管線的服務帳戶的權限。
   1. 按一下以返回服務帳戶清單。
   2. 按一下您用來執行管線的服務帳戶名稱。隨即顯示
      「**服務帳戶詳細資料**」頁面。

      如果您已按照為 Gemini Enterprise Agent Platform Pipelines 設定專案的指南中的指示操作，這就是您在
      [設定具有精細權限的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#service-account)一節中建立的同一個服務帳戶。否則，Gemini Enterprise Agent Platform 會使用
      Compute Engine 預設服務帳戶來執行管線。Compute Engine 預設
      服務帳戶的名稱格式如下：
      `PROJECT_NUMBER-compute@developer.gserviceaccount.com`
   3. 按一下「**權限**」分頁。
   4. 按一下「**授予存取權**」。隨即顯示「**新增主體**」面板。
   5. 在「**新增主體**」方塊中，輸入您在先前步驟中建立的服務帳戶的電子郵件地址。
   6. 在「**角色**」下拉式清單中，選取「**服務帳戶**」\>「**服務帳戶使用者**」。
   7. 按一下「**儲存**」
4.
   將環境變數 <var translate="no">GOOGLE_APPLICATION_CREDENTIALS</var>
   設定為包含服務帳戶金鑰的 JSON 檔案路徑。
   這個變數僅適用於目前的殼層工作階段，因此如果您開啟
   新的工作階段，請再次設定這個變數。

   **範例：** Linux 或 macOS


   將 <var translate="no">\[PATH\]</var> 替換為包含服務帳戶金鑰的 JSON 檔案
   路徑。

   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="[PATH]"
   ```

   例如：

   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="/home/user/Downloads/service-account-file.json"
   ```

   **範例：** Windows


   將 <var translate="no">\[PATH\]</var> 替換為包含服務帳戶金鑰的 JSON 檔案
   路徑，並將 <var translate="no">\[FILE_NAME\]</var> 替換為
   檔案名稱。

   使用 PowerShell：

   ```bash
   $env:GOOGLE_APPLICATION_CREDENTIALS="[PATH]"
   ```

   例如：

   ```bash
   $env:GOOGLE_APPLICATION_CREDENTIALS="C:\Users\username\Downloads\[FILE_NAME].json"
   ```

   使用命令提示字元：

   ```bash
   set GOOGLE_APPLICATION_CREDENTIALS=[PATH]
   ```

### 使用 Kubeflow Pipelines DSL 套件定義工作流程

`kfp.dsl` 套件包含領域特定語言 (DSL)，可用來
定義管線與元件並與其互動。

Kubeflow 管線元件是用來建立管線步驟的工廠函式。每個元件會描述該元件的
輸入、輸出與實作方式。舉例來說，在下列程式碼範例中，`ds_op` 就是一個元件。

元件可用來建立管線步驟。管線執行時，步驟會在其相依的資料可用時執行。舉例來說，訓練元件可以將 CSV 檔案做為輸入，並用
它來訓練模型。

```python
import kfp
from google.cloud import aiplatform
from google_cloud_pipeline_components.v1.dataset import ImageDatasetCreateOp
from google_cloud_pipeline_components.v1.automl.training_job import AutoMLImageTrainingJobRunOp
from google_cloud_pipeline_components.v1.endpoint import EndpointCreateOp, ModelDeployOp

project_id = PROJECT_ID
pipeline_root_path = PIPELINE_ROOT

# Define the workflow of the pipeline.
@kfp.dsl.pipeline(
    name="automl-image-training-v2",
    pipeline_root=pipeline_root_path)
def pipeline(project_id: str):
    # The first step of your workflow is a dataset generator.
    # This step takes a Google Cloud Pipeline Component, providing the necessary
    # input arguments, and uses the Python variable `ds_op` to define its
    # output. Note that here the `ds_op` only stores the definition of the
    # output but not the actual returned object from the execution. The value
    # of the object is not accessible at the dsl.pipeline level, and can only be
    # retrieved by providing it as the input to a downstream component.
    ds_op = ImageDatasetCreateOp(
        project=project_id,
        display_name="flowers",
        gcs_source="gs://cloud-samples-data/vision/automl_classification/flowers/all_data_v2.csv",
        import_schema_uri=aiplatform.schema.dataset.ioformat.image.single_label_classification,
    )

    # The second step is a model training component. It takes the dataset
    # outputted from the first step, supplies it as an input argument to the
    # component (see `dataset=ds_op.outputs["dataset"]`), and will put its
    # outputs into `training_job_run_op`.
    training_job_run_op = AutoMLImageTrainingJobRunOp(
        project=project_id,
        display_name="train-iris-automl-mbsdk-1",
        prediction_type="classification",
        model_type="CLOUD",
        dataset=ds_op.outputs["dataset"],
        model_display_name="iris-classification-model-mbsdk",
        training_fraction_split=0.6,
        validation_fraction_split=0.2,
        test_fraction_split=0.2,
        budget_milli_node_hours=8000,
    )

    # The third and fourth step are for deploying the model.
    create_endpoint_op = EndpointCreateOp(
        project=project_id,
        display_name = "create-endpoint",
    )

    model_deploy_op = ModelDeployOp(
        model=training_job_run_op.outputs["model"],
        endpoint=create_endpoint_op.outputs['endpoint'],
        automatic_resources_min_replica_count=1,
        automatic_resources_max_replica_count=1,
    )
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：這個管線執行所在的 Google Cloud 專案。
- <var translate="no">PIPELINE_ROOT_PATH</var>：指定您的[管線服務帳戶可以存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project.md.txt#service-account)的 Cloud Storage URI。管線執行的
  構件會儲存在管線根目錄中。Cloud Storage URI
  必須以 `gs://` 開頭。

  管線根目錄可以做為管線函式上 `@kfp.dsl.pipeline`
  註解的引數來設定，也可以在呼叫
  `create_run_from_job_spec` 建立管線執行時設定。

### 將管線編譯為 YAML 檔案

定義管線的工作流程之後，您可以將管線
編譯為 YAML 格式。YAML 檔案包含在 Agent Platform Pipelines 上執行管線所需的
所有資訊。

```python
from kfp import compiler

compiler.Compiler().compile(
    pipeline_func=pipeline,
    package_path='image_classif_pipeline.yaml'
)
```

### 提交管線執行

將管線的工作流程編譯為 YAML 格式之後，您可以使用
Gemini Enterprise Agent Platform Python 用戶端來提交並執行管線。

```python
import google.cloud.aiplatform as aip

# Before initializing, make sure to set the GOOGLE_APPLICATION_CREDENTIALS
# environment variable to the path of your service account.
aip.init(
    project=project_id,
    location=PROJECT_REGION,
)

# Prepare the pipeline job
job = aip.PipelineJob(
    display_name="automl-image-training-v2",
    template_path="image_classif_pipeline.yaml",
    pipeline_root=pipeline_root_path,
    parameter_values={
        'project_id': project_id
    }
)

job.submit()
```

請替換下列項目：

- <var translate="no">PROJECT_REGION</var>：這個管線執行所在的區域。

在上述範例中：

1. Kubeflow 管線會定義為 Python 函式。該函式會以 `@kfp.dsl.pipeline` 裝飾器標註，用來指定管線的名稱與根路徑。管線根路徑是儲存管線構件的位置。
2. 管線的工作流程步驟是使用 [Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt) 建立的。將某個元件的輸出做為另一個元件的輸入，即可將管線的工作流程定義為圖形。舉例來說：`training_job_run_op` 依附於 `ds_op` 的 `dataset` 輸出。
3. 您可以使用 `kfp.compiler.Compiler` 編譯管線。
4. 您可以使用 Gemini Enterprise Agent Platform Python 用戶端，在 Agent Platform Pipelines 上建立管線執行。執行管線時，您可以覆寫管線名稱與管線根路徑。管線執行可以依管線名稱分組。覆寫管線名稱有助於區分正式版與實驗性管線執行。

如要進一步瞭解如何建立管線，請參閱[建立 Kubeflow 管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline#build-pipeline)一節，並[參閱範例與教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/notebooks#general-tutorials)。

## 在本機測試管線 (選用)

定義管線與元件之後，您可以在本機編寫環境中執行程式碼來測試元件程式碼。在本機執行管線或元件，可以在遠端環境 (例如 Agent Platform Pipelines) 中[建立管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)之前，找出並偵錯潛在問題。如要進一步瞭解如何在本機執行管線與元件，請參閱
[KFP 文件](https://www.kubeflow.org/docs/components/pipelines/v2/introduction)中的[本機執行](https://www.kubeflow.org/docs/components/pipelines/v2/local-execution)。

> [!NOTE]
> **注意：** 如果有任何元件需要驗證才能使用 Google Cloud 服務，您就無法在本機測試管線程式碼。這類元件包括 Google Cloud Pipeline Components。[進一步瞭解本機執行的限制。](https://www.kubeflow.org/docs/components/pipelines/v2/local-execution/#limitations)

本頁說明如何定義並執行由兩個工作組成的管線。

### 設定本機環境

1. 選用：[安裝 Docker](https://docs.docker.com/engine/install/)。

   > [!NOTE]
   > **注意：** 如要確認是否已安裝 Docker，請執行下列指令：
   > `docker --version`
   > 如果無法使用這個指令，則表示您需要安裝 Docker。

2. 使用下列程式碼範例定義入門管線：

   ```python
   from kfp import dsl

   # Define a component to add two numbers.
   @dsl.component
   def add(a: int, b: int) -> int:
       return a + b

   # Define a simple pipeline using the component.
   @dsl.pipeline
   def addition_pipeline(x: int, y: int, z: int) -> int:
       task1 = add(a=x, b=y)
       task2 = add(a=task1.output, b=z)
       return task2.output
   ```

### 叫用本機執行

使用 `local.init()` 函式初始化本機工作階段。使用 `local.init()` 時，KFP SDK 會在您呼叫管線與元件時於本機執行這些管線與元件。

使用 `local.init()` 時，您必須指定執行器類型。執行器類型表示 KFP 應如何執行每項工作。

使用下列範例指定 `DockerRunner` 執行器類型，讓每項工作都在容器中執行。如要進一步瞭解 KFP 支援的本機執行器，請參閱 KFP 文件中的[本機執行器](https://www.kubeflow.org/docs/components/pipelines/v2/local-execution/#local-runners)。

```python
from kfp import local

local.init(runner=local.DockerRunner())

pipeline_task = addition_pipeline(x=1, y=2, z=3)
```

使用下列程式碼查看管線工作在本機執行後的輸出：

```python
print(f'Result: {pipeline_task.output}')
```

## 建立 Kubeflow 管線

請使用下列程序建立管線。

1. 將管線設計為一系列元件。為提高重複使用性，每個元件應只有單一職責。請盡可能將管線設計為重複使用經驗證的元件，例如 [Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt)。

   [進一步瞭解如何設計管線](https://www.kubeflow.org/docs/components/pipelines/v2/hello-world/)。
2. 使用 Kubeflow Pipelines SDK 建立實作 ML 工作流程所需的任何自訂元件。元件是自成一體的程式碼組合，可執行 ML 工作流程中的某個步驟。請使用下列選項建立管線元件。

   - 將元件的程式碼封裝為容器映像檔。這個選項可讓您在管線中加入以任何語言撰寫的程式碼，只要該語言可以封裝為容器映像檔即可。

     [瞭解如何建立 Kubeflow 管線元件](https://www.kubeflow.org/docs/components/pipelines/v2/components/)。
   - 將元件的程式碼實作為獨立的 Python 函式，並使用 Kubeflow Pipelines SDK 將函式封裝為元件。這個選項可讓您更輕鬆地建立以 Python 為基礎的元件。

     [瞭解如何建立以 Python 函式為基礎的元件](https://www.kubeflow.org/docs/components/pipelines/v2/components/lightweight-python-components/)。
3. 將管線建立為 Python 函式。

   [進一步瞭解如何將管線定義為 Python 函式](https://www.kubeflow.org/docs/components/pipelines/v2/pipelines/pipeline-basics/)。
4. 使用 Kubeflow Pipelines SDK 編譯器編譯管線。

   ```python
   from kfp import compiler

   compiler.Compiler().compile(
       pipeline_func=PIPELINE_FUNCTION,
       package_path=PIPELINE_PACKAGE_PATH)
   ```

   請替換下列項目：
   - <var translate="no">PIPELINE_FUNCTION</var>：管線函式的名稱。
   - <var translate="no">PIPELINE_PACKAGE_PATH</var>：儲存已編譯管線的路徑。
5. [使用 Google Cloud 控制台或 Python 執行管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)。

## 在管線中存取 Google Cloud 資源

如果您在執行管線時未指定服務帳戶，Agent Platform Pipelines 會使用 Compute Engine 預設服務帳戶來執行管線。Agent Platform Pipelines 也會使用管線執行的服務帳戶，授權管線存取 Google Cloud 資源。Compute Engine 預設服務帳戶預設具有[**Project Editor** 角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#basic)。這可能會讓您的管線對 Google Cloud 專案中的 Google Cloud 資源擁有過多的存取權。

建議您[建立服務帳戶來執行管線，然後授予這個帳戶對執行管線所需的 Google Cloud 資源的精細權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#service-account)。

進一步瞭解如何使用 Identity and Access Management [建立服務帳戶](https://docs.cloud.google.com/iam/docs/creating-managing-service-accounts)及[管理授予服務帳戶的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

## 讓管線保持最新狀態

用來建立及執行管線的 SDK 用戶端與容器映像檔會定期更新至新版本，以修補安全性漏洞並新增功能。如要讓管線與最新版本保持同步，建議您執行下列操作：

- 查看 [Gemini Enterprise Agent Platform 框架支援政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/framework-support-policy.md.txt)與
  [支援的框架清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#pipelines)。

- 訂閱 [Gemini Enterprise Agent Platform 版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes.md.txt)以及您所使用 SDK 的 PyPi.org RSS 動態消息 ([Kubeflow Pipelines](https://www.kubeflow.org/docs/components/pipelines/overview/) SDK、[Google Cloud Pipeline Components SDK](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/index.html) 或
  [TFX SDK](https://github.com/tensorflow/tfx))，以掌握新版本資訊。

- 如果管線範本或定義參照了含有安全性漏洞的容器，請執行下列操作：

  1. 安裝最新修補版本的 SDK。

  2. 重新建立並重新編譯管線範本或定義。

  3. 將範本或定義重新上傳至 Artifact Registry 或 Cloud Storage。

## 後續步驟

- 參閱 [Agent Platform Pipelines 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)，進一步瞭解如何協調 ML 工作流程。
- 瞭解如何[執行管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)。
- [將管線執行的結果視覺化並加以分析](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/visualize-pipeline)。
