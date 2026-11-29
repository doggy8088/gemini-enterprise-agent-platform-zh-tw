---
title: "Google Cloud Pipeline Components 標籤傳播"
original_title: "GCPC label propagation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-label-propagation"
lastmod: "2026-11-20T00:24:58+00:00"
---

視元件類型、資源類型與 Google Cloud Pipeline Components SDK 版本而定，Agent Platform Pipelines 會自動將管線執行的標籤傳播到從 Google Cloud Pipeline Components 產生的資源，或要求您自行為產生的資源加上標籤。對於使用者定義的元件，您需要在元件程式碼中撰寫邏輯，從環境變數取得標籤並附加到資源上。如需更多資訊，請參閱 [從使用者定義的元件產生的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-label-propagation.md.txt#user_defined_components)。

## 自動加上標籤的資源

無論使用哪個版本的 Google Cloud Pipeline Components SDK，Agent Platform Pipelines 都會自動為下列資源加上標籤：

### `CustomJob` 資源

Agent Platform Pipelines 會自動將管線執行的標籤傳播到 [`CustomJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/customjob-component.md.txt) 資源。下列元件在所有版本的 Google Cloud Pipeline Components SDK 中都支援這項功能：

- [`CustomTrainingJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.CustomTrainingJobOp)

- [`create_custom_training_job_from_component`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component)

- [`ForecastingValidationOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/forecasting.html#v1.forecasting.ForecastingValidationOp)

- [`ForecastingPrepareDataForTrainOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/forecasting.html#v1.forecasting.ForecastingPrepareDataForTrainOp)

## 使用 Google Cloud Pipeline Components SDK 第 1.0.31 版或更新版本時自動加上標籤的資源

如果您使用 Google Cloud Pipeline Components SDK 第 1.0.31 版或更新版本，Agent Platform Pipelines 會自動為下列資源加上標籤：

### `BatchPredictionJob` 資源

如果您使用 Google Cloud Pipeline Components SDK 第 1.0.31 版或更新版本，Agent Platform Pipelines 會自動將管線執行的標籤傳播到從 [`ModelBatchPredictOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/batch_predict_job.html#v1.batch_predict_job.ModelBatchPredictOp) 元件產生的 `BatchPredictionJob` 資源。

### Gemini Enterprise `endpoint` 資源

如果您使用 Google Cloud Pipeline Components SDK 第 1.0.31 版或更新版本，Agent Platform Pipelines 會自動將管線執行的標籤傳播到從 [`EndpointCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.EndpointCreateOp) 元件產生的 Gemini Enterprise API `endpoint` 資源。

### `HyperparameterTuningJob` 資源

如果您使用 Google Cloud Pipeline Components SDK 第 1.0.31 版或更新版本，Agent Platform Pipelines 會自動將管線執行的標籤傳播到從 [`HyperparameterTuningJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/hyperparameter_tuning_job.html#v1.hyperparameter_tuning_job.HyperparameterTuningJobRunOp) 元件產生的 `HyperparameterTuningJob` 資源。

### Gemini Enterprise API 資料集資源

如果您使用 Google Cloud Pipeline Components SDK 第 1.0.31 版或更新版本，Agent Platform Pipelines 會自動將管線執行的標籤傳播到從下列 [Gemini Enterprise API 元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/dataset-component.md.txt) 產生的 Gemini Enterprise API 資料集資源：

- [`ImageDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.ImageDatasetCreateOp)

- [`TabularDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TabularDatasetCreateOp)

- [`TextDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TextDatasetCreateOp)

- [`TimeSeriesDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TimeSeriesDatasetCreateOp)

- [`VideoDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.VideoDatasetCreateOp)

### Google Cloud BigQuery 工作資源

如果您使用 Google Cloud Pipeline Components SDK 第 1.0.31 版或更新版本，Agent Platform Pipelines 會自動將管線執行的標籤傳播到從任何 [BigQuery ML 元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-list.md.txt#bqml_components) 產生的 Google Cloud BigQuery 工作資源。

### Google Cloud Managed Service for Apache Spark 工作資源

如果您使用 Google Cloud Pipeline Components SDK 第 1.0.31 版或更新版本，Agent Platform Pipelines 會自動將管線執行的標籤傳播到從任何 [Managed Service for Apache Spark 元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-list.md.txt#dataproc_sl_components) 產生的 Google Cloud Managed Service for Apache Spark 工作資源。

### `TrainingPipeline` 與 `Model` 資源

如果您使用 Google Cloud Pipeline Components SDK 第 1.0.31 版或更新版本，Agent Platform Pipelines 會自動將管線執行的標籤傳播到從下列 [AutoML 元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-list.md.txt#experimental_automl_components) 產生的 `TrainingPipeline` 與 `Model` 資源：

- [`AutoMLImageTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLImageTrainingJobRunOp)

- [`AutoMLTextTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLTextTrainingJobRunOp)

- [`AutoMLVideoTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLVideoTrainingJobRunOp)

- [`AutoMLForecastingTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLForecastingTrainingJobRunOp)

### Google Cloud BigQuery 資料表資源

如果您使用 Google Cloud Pipeline Components SDK 第 1.0.31 版或更新版本，Agent Platform Pipelines 會自動將管線執行的標籤傳播到從 [`ForecastingPreprocessingOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/forecasting.html#v1.forecasting.ForecastingPreprocessingOp) 元件產生的 Google Cloud BigQuery 資料表資源。

## 不會自動加上標籤的資源

無論使用哪個版本的 Google Cloud Pipeline Components SDK，Agent Platform Pipelines 都不會自動為下列資源加上標籤：

### Google Cloud Dataflow 資源

Agent Platform Pipelines 不會自動為 [`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp) 元件產生的 Dataflow 資源加上標籤。您可以在程式碼中加入指示，為資源加上標籤。

請使用下列程式碼範例，將計費標籤從管線執行傳播到使用 [`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp) 元件產生的任何 Google Cloud Dataflow 資源：

```python
  import argparse
  import apache_beam as beam
  ...
  def run(argv=None):
    parser = argparse.ArgumentParser()
    # Don't add `--labels` to the argument list, so that they will be passed to the pipeline_options 
    parser.add_argument('--input', ...)
    parser.add_argument('--output', ...)
  ...
    known_args, pipeline_args = parser.parse_known_args(argv)
    pipeline_options = PipelineOptions(pipeline_args)
    with beam.Pipeline(options=pipeline_options) as p:
```

### 從使用者定義的元件產生的資源

Agent Platform Pipelines 不會自動為從使用者定義的元件產生的 Google Cloud 資源加上標籤。您可以在程式碼中加入指示，從環境變數 `VERTEX_AI_PIPELINES_RUN_LABELS` 取得標籤，並在執行階段將這些標籤附加到使用該元件產生的 Google Cloud 資源上。

環境變數 `VERTEX_AI_PIPELINE_RUN_LABELS` 包含以 JSON 格式表示的鍵值對標籤。

例如：`{ "label1_key": "label1_value", "label2_key": "label2_value", ...}`

如果您使用 Agent Platform SDK for Python，請在元件程式碼中使用下列程式碼範例，將標籤從環境變數傳播到從該元件產生的新資源：

```python
import os
import json
from google.cloud import aiplatform

aiplatform.init(
  project='PROJECT_ID',
  location='LOCATION'
)

aiplatform.RESOURCE.create(
  ...
  json.loads(os.getenv("VERTEX_AI_PIPELINES_RUN_LABELS"))
)
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：包含管線執行的 Google Cloud 專案。

- <var translate="no">LOCATION</var>：管線執行所在的位置。

- <var translate="no">RESOURCE</var>：從元件產生的 Google Cloud 資源，例如 `CustomJob` 或 `Model`。

您也可以使用 `gcp_labels_util.attach_system_labels` 公用程式，如果您想使用 Python 來剖析環境變數。只有在您能夠存取 Google Cloud Pipeline Components 程式庫且使用 Python 的情況下，才能使用這個公用程式。如需更多資訊，請參閱 [GitHub 上公用程式函式的原始碼](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/container/v1/gcp_launcher/utils/gcp_labels_util.py)。

## 不支援標籤的資源

Agent Platform Pipelines 不支援將計費標籤傳播到下列資源：

### ML Metadata 資源

ML Metadata 資源會在存放區層級計費。您無法使用計費標籤來瞭解資源層級的成本。

### Cloud Storage 資源

Agent Platform Pipelines 不會將計費標籤傳播到 Cloud Storage 資源，例如 Cloud Storage 儲存桶。

## 後續步驟

- [瞭解管線執行成本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt)
