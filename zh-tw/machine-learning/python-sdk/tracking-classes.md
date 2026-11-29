---
title: "追蹤類別"
original_title: "Tracking classes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/tracking-classes"
lastmod: "2026-11-20T00:25:16+00:00"
---

Agent Platform SDK for Python 包含可協助視覺化、量測與追蹤的類別。這些類別可分為三種類型：

- 使用中繼資料追蹤機器學習 (ML) 工作流程中資源的類別
- 用於 Experiments on Agent Platform 的類別
- 用於 Agent Platform Vertex AI TensorBoard 的類別

下列主題概述 Agent Platform SDK for Python 中與追蹤及監控 ML 工作流程相關的類別。

## 中繼資料類別

您可以使用 Agent Platform SDK for Python 建立 Gemini Enterprise Agent Platform ML Metadata，協助您追蹤及分析 ML 工作流程中的中繼資料。如需進一步瞭解，請參閱 [Gemini Enterprise Agent Platform ML Metadata 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt)。

### [`Artifact`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Artifact.md.txt) {: id="artifact-class"}

[`Artifact`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Artifact.md.txt) 類別代表 Gemini Enterprise Agent Platform 中構件的中繼資料。構件是由 ML 工作流程產生的獨立實體或資料片段。構件的範例包括[資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt)或[模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt)。如需進一步瞭解，請參閱[追蹤執行作業與構件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/track-executions-artifacts.md.txt)。

建立 [`Artifact`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Artifact.md.txt) 資源時，您需要指定其結構描述。每種類型的構件都有專屬的結構描述。例如，`system.Dataset` 結構描述代表資料集，`system.Metrics` 結構描述代表評估指標。如需進一步瞭解，請參閱[如何使用系統結構描述](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/system-schemas.md.txt#how-to-use-system-schemas)。

下列範例程式碼示範如何建立代表模型的 [`Artifact`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Artifact.md.txt) 資源：

```python
model_artifact = aiplatform.Artifact.create(
        schema_title="system.Model",
        display_name=PREPROCESSED_DATASET_NAME,
        uri=PREPROCESSED_DATASET_URI,
)
```

### [`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution.md.txt)

[`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution.md.txt) 類別代表 Gemini Enterprise Agent Platform 中執行作業的中繼資料。執行作業是 ML 工作流程中的一個步驟。執行作業的範例包括資料處理、訓練與模型評估。執行作業可以取用構件（例如資料集），並產生構件（例如模型）。

使用 [`aiplatform.start_execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_start_execution) 建立 [`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution.md.txt) 資源。建立 [`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution.md.txt) 資源後，請使用相同的 [`aiplatform.start_execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_start_execution) 方法，並將其 `resume` 參數設為 `True` 來繼續執行。

下列範例程式碼示範如何建立 [`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution.md.txt) 資源：

```python
with aiplatform.start_execution(schema_title='system.ContainerExecution',
                                display_name='trainer') as execution:
    execution.assign_input_artifacts([my_artifact])
    model = aiplatform.Artifact.create(uri='gs://my-uri', schema_title='system.Model')
    execution.assign_output_artifacts([model])
```

## Vertex AI Experiments 類別

您可以使用 Agent Platform SDK for Python 建立並執行 Experiments on Agent Platform。使用 Experiments on Agent Platform 追蹤已記錄的指標與參數，協助您分析及最佳化 ML 工作流程。如需進一步瞭解，請參閱 [Experiments on Agent Platform 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments)。

如要進一步瞭解如何使用 [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment.md.txt) 與 [`ExperimentRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun.md.txt) 類別，請嘗試下列其中一個教學課程：

- [為自訂訓練建立 Experiments on Agent Platform 血緣關係](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/build_model_experimentation_lineage_with_prebuild_code.ipynb)
- [追蹤本機訓練模型的參數與指標](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_local_trained_models.ipynb)
- [使用 Experiments on Agent Platform 比較管道執行作業](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_pipeline_runs.ipynb)
- [開始使用 Experiments on Agent Platform](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments.ipynb)

### [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment.md.txt)

[`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment.md.txt) 類別代表 Gemini Enterprise Agent Platform 中的實驗。使用實驗可透過不同設定（例如多個輸入構件與超參數）分析其[*實驗執行作業*](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-manage-exp-run.md.txt)與[*管道執行作業*](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)。

建立 [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment.md.txt) 資源有兩種方式：

1. 建立 [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment.md.txt) 的建議方式，是在呼叫 [`aiplatform.init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_init) 時將實驗名稱指定為參數：

   ```python
   # In a real world scenario it's likely you would specify more parameters
   # when you call aiplatform.init. This sample shows only how to use the
   # parameter used to create an Experiment.

   # Specify a name for the experiment
   EXPERIMENT_NAME = "your-experiment-name"

   # Create the experiment
   aiplatform.init(experiment=EXPERIMENT_NAME)
   ```
2. 您也可以呼叫 [`aiplatform.Experiment.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment.md.txt#google_cloud_aiplatform_Experiment_create) 來建立 [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment.md.txt)。[`aiplatform.Experiment.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment.md.txt#google_cloud_aiplatform_Experiment_create) 會建立 [`Experiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment.md.txt) 資源，但不會將其設定為全域環境。因此，您無法使用 [`aiplatform.start_run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_start_run) 來執行實驗。下列範例程式碼示範如何使用 [`aiplatform.Experiment.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Experiment.md.txt#google_cloud_aiplatform_Experiment_create) 建立實驗，然後執行實驗：

   ```python
   # Specify a name for the experiment
   EXPERIMENT_NAME = "your-experiment-name"
   EXPERIMENT_RUN_NAME = "your-run"

   # Create the experiment
   experiment = aiplatform.Experiment.create(experiment_name=EXPERIMENT_NAME)
   experiment_run = aiplatform.ExperimentRun.create(EXPERIMENT_RUN_NAME, experiment=EXPERIMENT_NAME)
   ```

### [`ExperimentRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun.md.txt)

[`ExperimentRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun.md.txt) 類別代表實驗的一次執行作業。

下列範例程式碼示範如何建立並啟動實驗執行作業，然後使用該執行作業取得實驗相關資訊。如要刪除實驗執行作業，請取得 [`ExperimentRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun.md.txt) 執行個體的參照，並呼叫其 [`delete`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun.md.txt#google_cloud_aiplatform_ExperimentRun_delete) 方法。

```python
# Specify your project name, location, experiment name, and run name
PROJECT_NAME = "my-project"
LOCATION = "us-central1"
EXPERIMENT_NAME = "experiment-1"
RUN_NAME = "run-1"

# Create the experiment to run
aiplatform.init(experiment=EXPERIMENT_NAME,
                project=PROJECT_NAME,
                location=LOCATION)

# Create and run an ExperimentRun resource. Next, you can use it to get
# information about your experiment. For example, you can log parameters and
# metrics with specified key-value pairs.
with aiplatform.start_run(RUN_NAME):
     aiplatform.log_params({'learning_rate': 0.1, 'dropout_rate': 0.2})
     aiplatform.log_metrics({'accuracy': 0.9, 'recall': 0.8})

# Get a reference to the ExperimentRun resource, get the parameters logged to
# the run, get the summary metrics logged to the run, then delete it.
with aiplatform.start_run(RUN_NAME, resume=True) as run:
     run.get_params()
     run.get_metrics()
     run.delete()

```

## Vertex AI TensorBoard 類別

Agent Platform SDK for Python 包含類別，可用於開放原始碼 [Vertex AI TensorBoard](https://www.tensorflow.org/tensorboard/get_started) 的代管版本。Vertex AI TensorBoard 是用來在 ML 工作流程期間監控量測結果與視覺化呈現的工具。如需進一步瞭解，請參閱 [開始使用 Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction)。

如要進一步瞭解如何使用 Agent Platform SDK for Python 搭配 Vertex AI TensorBoard，請嘗試下列其中一個筆記本教學課程：

- [使用 Cloud Profiler 分析模型訓練效能](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/custom_training_tensorboard_profiler.ipynb)
- [使用自訂容器的 Vertex AI TensorBoard 自訂訓練。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_custom_container.ipynb)
- [使用預先建置容器的 Vertex AI TensorBoard 自訂訓練](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_prebuilt_container.ipynb)
- [使用 HParams 資訊主頁進行 Vertex AI TensorBoard 超參數微調](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_hyperparameter_tuning_with_hparams.ipynb)
- [使用 Cloud Profiler 分析模型的訓練效能](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb)
- [在使用預先建置容器的自訂訓練中，使用 Cloud Profiler 分析模型的訓練效能](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb)

### [`Tensorboard`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Tensorboard.md.txt)

[`Tensorboard`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Tensorboard.md.txt) 類別代表儲存 Vertex AI TensorBoard 實驗的代管資源。您需要在實驗可視覺化之前建立 [`Tensorboard`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Tensorboard.md.txt) 執行個體。您可以在 Google Cloud 專案中建立多個 [`Tensorboard`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Tensorboard.md.txt) 執行個體。

下列範例程式碼示範如何建立 [`Tensorboard`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Tensorboard.md.txt) 執行個體：

```python
# Specify your project name, location, and the name of your Tensorboard
PROJECT_NAME = "my-project"
LOCATION = "us-central1"
TENSORBOARD_NAME = "my-tensorboard"

aiplatform.init(project=PROJECT_NAME, location=LOCATION)

tensorboard = aiplatform.Tensorboard.create(
    display_name=TENSORBOARD_NAME,
    project=PROJECT_NAME,
    location=LOCATION,
)

```

### [`TensorboardExperiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardExperiment.md.txt)

[`TensorboardExperiment`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardExperiment.md.txt) 代表一組 [`TensorboardRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardRun.md.txt) 物件。[`TensorboardRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardRun.md.txt) 執行個體代表 Tensorboard 中訓練工作執行作業的結果。

### [`TensorboardRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardRun.md.txt)

[`TensorboardRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardRun.md.txt) 類別的執行個體會對應至 Tensorboard 中的訓練工作執行作業，該執行作業具有一組指定的超參數、模型定義、資料集等項目。

### [`TensorboardTimeSeries`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardTimeSeries.md.txt)

[`TensorboardTimeSeries`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TensorboardTimeSeries.md.txt) 類別代表在訓練執行作業中產生的序列。

## 後續步驟

- 瞭解 [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)。
