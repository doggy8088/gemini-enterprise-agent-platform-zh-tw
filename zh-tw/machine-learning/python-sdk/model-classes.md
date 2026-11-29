---
title: "模型類別"
original_title: "Model classes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/model-classes"
lastmod: "2026-11-20T00:25:30+00:00"
---

Agent Platform SDK 包含 [`Model`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt) 類別，可用來處理您訓練完成、接著用於預測的模型。SDK 也包含 [`ModelEvaluation`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ModelEvaluation.md.txt) 類別，可用來評估已訓練 AutoML 模型的指標。如需進一步瞭解模型，請參閱[訓練並使用自己的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview)。

### [`Model`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt)

[`Model`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt) 類別代表已在 Gemini Enterprise Agent Platform Model Registry 中註冊的已訓練模型。您可以使用已訓練的模型產生預測。

使用 [`aiplatform.Model()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#parameters) 方法尋找模型並傳回其參照。您可以透過名稱或 ID 指定模型。由於專案中可能有多個模型共用相同名稱，建議您使用模型 ID 指定模型。下列程式碼範例示範如何使用模型 ID 尋找現有模型並傳回其參照：

```python
MODEL_ID="my-sample-model-ID"
model = aiplatform.Model(model_name=MODEL_ID)
```

取得已訓練模型的參照後，您可以使用 [`Model`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt) 的[屬性](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#properties)與[方法](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#methods)來處理模型並取得預測。

#### 建立已註冊的模型

如要建立已在 Gemini Enterprise Agent Platform Model Registry 中註冊的模型資源，請在訓練工作類別上呼叫 `run` 方法。下列方法會建立模型、訓練模型、在 Gemini Enterprise Agent Platform Model Registry 中註冊模型，然後傳回模型的參照。

- [`AutoMLForecastingTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLForecastingTrainingJob.md.txt#google_cloud_aiplatform_AutoMLForecastingTrainingJob_run)
- [`AutoMLImageTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLImageTrainingJob.md.txt#google_cloud_aiplatform_AutoMLImageTrainingJob_run)
- [`AutoMLTabularTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLTabularTrainingJob.md.txt#google_cloud_aiplatform_AutoMLTabularTrainingJob_run)
- [`AutoMLTextTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLTextTrainingJob.md.txt#google_cloud_aiplatform_AutoMLTextTrainingJob_run)
- [`AutoMLVideoTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLVideoTrainingJob.md.txt#google_cloud_aiplatform_AutoMLVideoTrainingJob_run)
- [`CustomContainerTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob.md.txt#google_cloud_aiplatform_CustomContainerTrainingJob_run)
- [`CustomPythonPackageTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob.md.txt#google_cloud_aiplatform_CustomPythonPackageTrainingJob_run)
- [`CustomTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt#google_cloud_aiplatform_CustomTrainingJob_run)

下列範例程式碼示範如何建立 `CustomTrainingJob` 資源，然後使用其 `run` 方法建立模型、訓練模型、在 Gemini Enterprise Agent Platform Model Registry 中註冊模型，並傳回模型的參照：

```python
# Create a custom training job using a script
job = aiplatform.CustomTrainingJob(
    display_name="my-training-job",
    script_path="task.py",
    container_uri="us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest",
    requirements=["google-cloud-bigquery>=2.20.0", "db-dtypes", "protobuf<3.20.0"],
    model_serving_container_image_uri="us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-8:latest",
)

# Create and train your model using a BigQuery dataset. The method
# returns a reference to the trained model.
model = job.run(
    dataset=dataset,
    model_display_name="my-model-name",
    bigquery_destination=f"bq://{project_id}",
    args=CMDARGS,
)
```

#### 建立未註冊的模型

如要建立未向 Gemini Enterprise Agent Platform Model Registry 註冊的模型，請使用 [`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt) 類別及其 `run` 方法。[`CustomJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt#google_cloud_aiplatform_CustomJob_run) 方法會訓練模型，但不會在 Gemini Enterprise Agent Platform Model Registry 中註冊模型，也不會傳回模型的參照。

如果您使用 `CustomJob` 類別，需要使用指令碼將模型寫入某個位置，例如 Cloud Storage 值區。如需進一步瞭解，請參閱[匯出已訓練的 ML 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#export)。

#### 註冊模型

如果您的模型尚未向 Gemini Enterprise Agent Platform Model Registry 註冊，則需要註冊模型，才能管理模型的生命週期。Gemini Enterprise Agent Platform Model Registry 是集中式存放區，可提供模型的總覽，方便您管理模型。如需進一步瞭解，請參閱[Gemini Enterprise Agent Platform Model Registry 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)。

Agent Platform SDK 提供下列方法，可將模型匯入 Gemini Enterprise Agent Platform Model Registry。按一下其中一個方法，可在 Agent Platform SDK 參考指南中進一步瞭解該方法。

- [`Model.upload`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#google_cloud_aiplatform_Model_upload)
- [`Model.upload_scikit_learn_model_file`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#google_cloud_aiplatform_Model_upload_scikit_learn_model_file)
- [`Model.upload_tensorflow_saved_model`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#google_cloud_aiplatform_Model_upload_tensorflow_saved_model)
- [`Model.upload_xgboost_model_file`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#google_cloud_aiplatform_Model_upload_xgboost_model_file)

#### 部署模型

註冊模型後，您需要在使用模型進行預測之前，先將模型部署至端點。使用 [`Model.deploy`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#google_cloud_aiplatform_Model_deploy) 方法將模型部署至 [`Endpoint`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/prediction-classes.md.txt#endpoint)。如需進一步瞭解，請參閱[將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。

### [`ModelEvaluation`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ModelEvaluation.md.txt)

使用 [`ModelEvaluation`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ModelEvaluation.md.txt) 類別取得 AutoML 模型的評估指標，例如精確率與召回率，以協助判斷模型的效能。如需進一步瞭解，請參閱 [Gemini Enterprise Agent Platform 中的模型評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction)。

下列程式碼範例示範如何列出模型的所有評估，該模型的模型 ID 為 `model-id`，位於專案 ID 為 `my-project` 的專案中，且位於 `us-central1` 區域：

```python
model = aiplatform.Model('projects/my-project/locations/us-central1/models/{model-id}')

evaluations = model.list_model_evaluations()
```

下列程式碼範例示範如何取得模型的模型評估，該模型的模型 ID 為 `model-id`，位於專案 ID 為 `my-project` 的專案中，且位於 `us-central1` 區域：

```python
model = aiplatform.Model('projects/my-project/locations/us-central1/models/{model-id}')

# Return the first evaluation with no arguments. You can also specify a model
# using its model ID.
evaluation = model.get_model_evaluation()

eval_metrics = evaluation.metrics
```

如要建立模型評估的參照，請使用其資源名稱，或使用模型 ID 與評估 ID。下列程式碼範例示範如何使用資源名稱建立模型評估的參照：

```python
evaluation = aiplatform.ModelEvaluation(
  evaluation_name='projects/my-project/locations/us-central1/
    models/{model-id}/evaluations/{evaluation-id}')

eval_metrics = evaluation.metrics
```

下列程式碼範例示範如何使用模型 ID 與評估 ID 建立模型評估的參照：

```python
evaluation.metrics = aiplatform.ModelEvaluation(
  evaluation_name={evaluation-id},
  model_id={model-id})

eval_metrics = evaluation.metrics
```

## 後續步驟

- 瞭解 [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)。
