---
title: "訓練類別"
original_title: "Training classes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/training-classes"
lastmod: "2026-11-20T00:25:09+00:00"
---

Agent Platform SDK 包含數個在訓練模型時使用的類別。大多數訓練類別用於建立、訓練並傳回您的模型。使用
[`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob.md.txt) 調整
訓練工作的超參數。使用
[`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt) 管理您的機器學習 (ML)
工作流程，讓您可以自動化並監控 ML 系統。

以下主題提供 Agent Platform SDK 中每個訓練相關類別的高階說明。

## 結構化資料的 AutoML 訓練類別

Agent Platform SDK 包含下列用於訓練結構化 AutoML 模型的類別。

### [`AutoMLForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLForecastingTrainingJob.md.txt)

[`AutoMLForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLForecastingTrainingJob.md.txt)
類別使用 `AutoML` 訓練方法來訓練並執行預測模型。`AutoML` 訓練方法是大多數預測用途的理想選擇。如果
您的用途無法受益於 [`SequenceToSequencePlusForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.SequenceToSequencePlusForecastingTrainingJob.md.txt)
與
[`TemporalFusionTransformerForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TemporalFusionTransformerForecastingTrainingJob.md.txt)
類別分別提供的 `Seq2seq` 或 `Temporal fusion transformer` 訓練方法，那麼 `AutoML` 很可能是最適合您預測需求的訓練方法。

如需示範如何使用
[`AutoMLForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLForecastingTrainingJob.md.txt) 的範例程式碼，請參閱 GitHub 上的 [Create a training pipeline forecasting sample](https://github.com/googleapis/python-aiplatform/blob/8ddc062669044ac0889d9f27c93a8b36c1140433/samples/model-builder/create_training_pipeline_forecasting_sample.py)。

### [`AutoMLTabularTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLTabularTrainingJob.md.txt)

[`AutoMLTabularTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLTabularTrainingJob.md.txt) 類別
代表一個建立、訓練並傳回 `AutoML` 表格模型的工作。如需進一步了解在 Gemini Enterprise Agent Platform 上訓練表格模型的資訊，請參閱
[Tabular data](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt#automl-models) 與 [Tabular data
overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview)。

以下範例程式碼片段示範如何使用 Agent Platform SDK 建立並執行 `AutoML` 表格模型：

```python
dataset = aiplatform.TabularDataset('projects/my-project/location/us-central1/datasets/{DATASET_ID}')

job = aiplatform.AutoMLTabularTrainingJob(
  display_name="train-automl",
  optimization_prediction_type="regression",
  optimization_objective="minimize-rmse",
)

model = job.run(
    dataset=dataset,
    target_column="target_column_name",
    training_fraction_split=0.6,
    validation_fraction_split=0.2,
    test_fraction_split=0.2,
    budget_milli_node_hours=1000,
    model_display_name="my-automl-model",
    disable_early_stopping=False,
)
```

### [`SequenceToSequencePlusForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.SequenceToSequencePlusForecastingTrainingJob.md.txt)

[`SequenceToSequencePlusForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.SequenceToSequencePlusForecastingTrainingJob.md.txt)
類別使用 `Seq2seq+` 訓練方法來訓練並執行預測模型。`Seq2seq+` 訓練方法是實驗的理想選擇。相較於
`AutoML` 選項，它的演算法更簡單，搜尋空間也更小。如果您想要快速取得結果，且資料集小於 1 GB，`Seq2seq+`
是不錯的選擇。

如需示範如何使用
[`SequenceToSequencePlusForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.SequenceToSequencePlusForecastingTrainingJob.md.txt) 的範例程式碼，請參閱 GitHub 上的 [Create a training pipeline forecasting Seq2seq sample](https://github.com/googleapis/python-aiplatform/blob/8ddc062669044ac0889d9f27c93a8b36c1140433/samples/model-builder/create_training_pipeline_forecasting_seq2seq_sample.py)。

### [`TemporalFusionTransformerForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TemporalFusionTransformerForecastingTrainingJob.md.txt)

[`TemporalFusionTransformerForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TemporalFusionTransformerForecastingTrainingJob.md.txt)
類別使用 Temporal Fusion Transformer (TFT) 訓練方法來訓練並執行預測模型。TFT 訓練方法實作以注意力為基礎的
深度神經網路 (DNN) 模型，透過多時域預測任務來產生預測結果。

如需示範如何使用
[`TemporalFusionTransformerForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TemporalFusionTransformerForecastingTrainingJob.md.txt) 的範例程式碼，
請參閱 GitHub 上的 [Create a training pipeline forecasting temporal fusion transformer
sample](https://github.com/googleapis/python-aiplatform/blob/8ddc062669044ac0889d9f27c93a8b36c1140433/samples/model-builder/create_training_pipeline_forecasting_tft_sample.py)。

### [`TimeSeriesDenseEncoderForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TimeSeriesDenseEncoderForecastingTrainingJob.md.txt)

[`TimeSeriesDenseEncoderForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TimeSeriesDenseEncoderForecastingTrainingJob.md.txt)
類別使用 Time-series Dense Encoder (TiDE) 訓練方法來訓練並執行預測模型。TiDE 使用
[多層感知器](https://arxiv.org/abs/2304.08424) (MLP)，兼具含共變數的線性預測模型速度與非線性相依性。
如需進一步了解 TiDE，請參閱
[Recent advances in deep long-horizon forecasting](https://research.google/blog/recent-advances-in-deep-long-horizon-forecasting/)
與這篇
[TiDE blog post](https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-forecasting)。

## 非結構化資料的 AutoML 訓練類別

Agent Platform SDK 包含下列用於訓練非結構化影像模型的類別：

### [`AutoMLImageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLImageTrainingJob.md.txt)

使用 [`AutoMLImageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLImageTrainingJob.md.txt) 類別
建立、訓練並傳回影像模型。如需進一步了解在 Gemini Enterprise Agent Platform 中使用影像資料模型的資訊，請參閱
[Image data](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt#automl-models)。

如需使用
[`AutoMLImageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLImageTrainingJob.md.txt) 類別的範例，請參閱
[AutoML image
classification](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/migration/sdk-automl-text-classification-batch-prediction.ipynb)
筆記本中的教學課程。

## 自訂資料訓練類別

您可以使用 Agent Platform SDK 自動化自訂訓練工作流程。如需了解如何使用 Gemini Enterprise Agent Platform 執行自訂訓練應用程式，請參閱 [Custom training overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)。

Agent Platform SDK 包含三個建立自訂訓練管道的類別。訓練管道接受一個輸入的 Gemini Enterprise Agent Platform 代管資料集，用以訓練模型，接著在訓練工作完成後傳回模型。三個自訂訓練管道類別建立訓練管道的方式各不相同。
[`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt) 使用 Python 指令碼，
[`CustomContainerTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob.md.txt) 使用自訂容器，
[`CustomPythonPackageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob.md.txt)
使用 Python 套件與預先建置的容器。

[`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt) 類別會建立自訂訓練工作，
但它不是管道。與自訂訓練管道不同，[`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt) 類別可以使用非 Gemini Enterprise Agent Platform 代管資料集的資料集來訓練模型，且不會傳回已訓練的模型。由於該類別接受不同類型的資料集且不會傳回已訓練的模型，因此相較於自訂訓練管道，它的自動化程度較低，但彈性更高。

### [`CustomContainerTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob.md.txt)

使用 [`CustomContainerTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob.md.txt)
類別，透過容器在 Gemini Enterprise Agent Platform 中啟動自訂訓練管道。

如需使用
[`CustomContainerTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob.md.txt) 類別的範例，
請參閱 [PyTorch Image Classification Multi-Node Distributed
Data Parallel Training on GPU using Gemini Enterprise Agent Platform Training with Custom Container](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/multi_node_ddp_nccl_vertex_training_with_custom_container.ipynb)
筆記本中的教學課程。

### [`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt)

使用 [`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt) 類別，透過指令碼在 Gemini Enterprise Agent Platform 中啟動自訂訓練工作。

訓練工作比訓練管道更具彈性，因為您不必受限於將資料載入 Gemini Enterprise Agent Platform 代管資料集，且訓練工作完成後也不會註冊模型的參照。舉例來說，您可能想使用 [`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt) 類別、其
[`from_local_script`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt#google_cloud_aiplatform_CustomJob_from_local_script)
方法與指令碼，從
[scikit-learn](https://scikit-learn.org/) 或
[TensorFlow](https://www.tensorflow.org/) 載入資料集；或者，您可能想在將已訓練的模型註冊至 Gemini Enterprise Agent Platform 之前，先分析或測試該模型。

如需進一步了解自訂訓練工作，包括提交自訂訓練工作前的需求、自訂工作包含的內容，以及 Python 程式碼範例，請參閱
[Create custom training jobs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#create_custom_job-python)。

由於
[`CustomJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt#google_cloud_aiplatform_CustomJob_run)
不會傳回已訓練的模型，因此您需要使用指令碼將模型構件寫入某個位置，例如 Cloud Storage 值區。如需進一步了解，
請參閱 [Export a trained ML model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#export)。

以下範例程式碼示範如何使用範例工作站集區規格建立並執行自訂工作。程式碼會將已訓練的模型寫入名為 *artifact-bucket* 的 Cloud Storage 值區。

```json
# Create a worker pool spec that specifies a TensorFlow cassava dataset and
# includes the machine type and Docker image. The Google Cloud project ID
# is 'project-id'.
worker_pool_specs=[
     {
        "replica_count": 1,
        "machine_spec": { "machine_type": "n1-standard-8",
                          "accelerator_type": "NVIDIA_TESLA_V100",
                          "accelerator_count": 1
        },
        "container_spec": {"image_uri": "gcr.io/{project-id}/multiworker:cassava"}
      },
      {
        "replica_count": 1,
        "machine_spec": { "machine_type": "n1-standard-8",
                          "accelerator_type": "NVIDIA_TESLA_V100",
                          "accelerator_count": 1
        },
        "container_spec": {"image_uri": "gcr.io/{project-id}/multiworker:cassava"}
      }
]

# Use the worker pool spec to create a custom training job. The custom training
# job artifacts are stored in the Cloud Storage bucket
# named 'artifact-bucket'.
your_custom_training_job = aiplatform.CustomJob(
                                      display_name='multiworker-cassava-sdk',
                                      worker_pool_specs=worker_pool_specs,
                                      staging_bucket='gs://{artifact-bucket}')

# Run the training job. This method doesn't return the trained model.
my_multiworker_job.run()
```

### [`CustomPythonPackageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob.md.txt)

使用
[`CustomPythonPackageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob.md.txt)
類別，透過 Python 套件在 Gemini Enterprise Agent Platform 中啟動自訂訓練管道。

如需使用
[`CustomPythonPackageTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob.md.txt)
類別的範例，請參閱
[Custom training using Python package, managed
text dataset, and TensorFlow serving
container](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/sdk/SDK_Custom_Training_Python_Package_Managed_Text_Dataset_Tensorflow_Serving_Container.ipynb)
筆記本中的教學課程。

### [`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt)

使用 [`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt) 類別，透過指令碼在 Gemini Enterprise Agent Platform 中啟動自訂訓練管道。

如需使用
[`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt) 類別的範例，請參閱
[Custom training image classification model for online prediction with
explainability](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/explainable_ai/sdk_custom_image_classification_online_explain.ipynb)
筆記本中的教學課程。

## 超參數訓練類別

Agent Platform SDK 包含一個用於超參數調整的類別。超參數調整會最佳化控管訓練流程的變數（稱為 *超參數* ），藉此提升模型的預測準確度。如需進一步了解，請參閱 [Overview of hyperparameter
tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview)。

### [`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob.md.txt)

使用 [`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob.md.txt) 類別
自動化訓練應用程式的超參數調整。

如需了解如何使用 [`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob.md.txt) 類別建立並調整自訂訓練模型，請參閱
[Hyperparameter tuning](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/migration/sdk-hyperparameter-tuning.ipynb) 教學課程。

如需了解如何使用 [`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob.md.txt) 類別為 TensorFlow 模型執行 Gemini Enterprise Agent Platform 超參數調整工作，請參閱
[Run hyperparameter tuning for a TensorFlow model](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/hyperparameter_tuning_tensorflow.ipynb) 教學課程。

## 管道訓練類別

管道會協調您在 Gemini Enterprise Agent Platform 中的 ML 工作流程。您可以使用管道自動化、監控並治理您的機器學習系統。如需進一步了解 Gemini Enterprise Agent Platform 中的管道，請參閱
[Introduction to Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)。

### [`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt)

[`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt) 類別的執行個體代表一個 Gemini Enterprise Agent Platform 管道。

有數本教學筆記本示範如何使用 [`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt) 類別：

- 如需了解如何執行 [Kubeflow Pipelines (KFP)](https://www.kubeflow.org/docs/components/pipelines/) 管道，請參閱
  [Pipeline control structures using the KFP SDK](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/control_flow_kfp.ipynb) 教學課程。

- 如需了解如何訓練 [scikit-learn](https://scikit-learn.org/stable/) 表格分類模型，並使用 Gemini Enterprise Agent Platform 管道建立批次預測工作，請參閱
  [Training and batch prediction with BigQuery source and destination for a custom tabular classification model](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_tabular_train_batch_pred_bq_pipeline.ipynb) 教學課程。

- 如需了解如何建置 AutoML 影像分類模型並使用 Gemini Enterprise Agent Platform 管道，請參閱
  [AutoML image classification pipelines using google-cloud-pipeline-components](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_automl_images.ipynb) 教學課程。

如需更多教學筆記本，請參閱 [Gemini Enterprise Agent Platform notebook tutorials](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/jupyter-notebooks.md.txt)。

## 後續步驟

- 了解 [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)。
