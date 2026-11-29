---
title: "Google Cloud Pipeline Components 清單"
original_title: "GCPC List"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-list"
lastmod: "2026-11-20T00:25:24+00:00"
---

Google Cloud Pipeline Components 分為兩個階段發布：

- 正式發布（v1.0 及更新版本）

- Preview

如要進一步瞭解，請參閱[發布階段說明](https://cloud.google.com/products#product-launch-stages)。

## 正式發布（1.0 及更新版本）元件

正式發布（GA）的 Google Cloud Pipeline Components 位於 Google Cloud Pipeline Components SDK 的 `v1` 命名空間。這些元件具有穩定的介面，可用於正式環境。

### AutoML 元件

#### AutoML 預測元件

Google Cloud SDK 包含下列與 AutoML 預測相關的運算子：


- [`ProphetTrainerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/forecasting.html#v1.automl.forecasting.ProphetTrainerOp)

<br />

#### AutoML 表格元件

Google Cloud SDK 包含下列與 AutoML 表格相關的運算子：


- [`CvTrainerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.CvTrainerOp)
- [`EnsembleOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.EnsembleOp)
- [`FinalizerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.FinalizerOp)
- [`InfraValidatorOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.InfraValidatorOp)
- [`SplitMaterializedDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.SplitMaterializedDataOp)
- [`Stage1TunerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.Stage1TunerOp)
- [`StatsAndExampleGenOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.StatsAndExampleGenOp)
- [`TrainingConfiguratorAndValidatorOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.TrainingConfiguratorAndValidatorOp)
- [`TransformOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/tabular.html#v1.automl.tabular.TransformOp)

<br />

#### AutoML 訓練工作元件

Google Cloud SDK 包含下列與 AutoML 訓練工作相關的運算子：


- [`AutoMLForecastingTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLForecastingTrainingJobRunOp)
- [`AutoMLImageTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLImageTrainingJobRunOp)
- [`AutoMLTabularTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLTabularTrainingJobRunOp)
- [`AutoMLTextTrainingJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/automl/training_job.html#v1.automl.training_job.AutoMLTextTrainingJobRunOp)

<br />

### 批次預測元件

Google Cloud SDK 包含下列與批次預測相關的運算子：


- [`ModelBatchPredictOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/batch_predict_job.html#v1.batch_predict_job.ModelBatchPredictOp)

<br />

### BigQuery ML 元件

Google Cloud SDK 包含下列使用 BigQuery 建立及執行機器學習模型的運算子：


- [`BigqueryCreateModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryCreateModelJobOp)
- [`BigqueryDetectAnomaliesModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryDetectAnomaliesModelJobOp)
- [`BigqueryDropModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryDropModelJobOp)
- [`BigqueryEvaluateModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryEvaluateModelJobOp)
- [`BigqueryExplainForecastModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryExplainForecastModelJobOp)
- [`BigqueryExplainPredictModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryExplainPredictModelJobOp)
- [`BigqueryExportModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryExportModelJobOp)
- [`BigqueryForecastModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryForecastModelJobOp)
- [`BigqueryMLAdvancedWeightsJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLAdvancedWeightsJobOp)
- [`BigqueryMLArimaCoefficientsJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLArimaCoefficientsJobOp)
- [`BigqueryMLArimaEvaluateJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLArimaEvaluateJobOp)
- [`BigqueryMLCentroidsJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLCentroidsJobOp)
- [`BigqueryMLConfusionMatrixJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLConfusionMatrixJobOp)
- [`BigqueryMLFeatureImportanceJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLFeatureImportanceJobOp)
- [`BigqueryMLFeatureInfoJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLFeatureInfoJobOp)
- [`BigqueryMLGlobalExplainJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLGlobalExplainJobOp)
- [`BigqueryMLPrincipalComponentInfoJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLPrincipalComponentInfoJobOp)
- [`BigqueryMLPrincipalComponentsJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLPrincipalComponentsJobOp)
- [`BigqueryMLRecommendJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLRecommendJobOp)
- [`BigqueryMLReconstructionLossJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLReconstructionLossJobOp)
- [`BigqueryMLRocCurveJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLRocCurveJobOp)
- [`BigqueryMLTrainingInfoJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLTrainingInfoJobOp)
- [`BigqueryMLTrialInfoJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLTrialInfoJobOp)
- [`BigqueryMLWeightsJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryMLWeightsJobOp)
- [`BigqueryPredictModelJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryPredictModelJobOp)
- [`BigqueryQueryJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html#v1.bigquery.BigqueryQueryJobOp)

<br />

### 自訂工作元件

Google Cloud SDK 包含下列運算子，可將 KFP 元件做為 Gemini Enterprise 自訂訓練工作執行：


- [`CustomTrainingJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.CustomTrainingJobOp)

<br />

### Dataflow 元件

Google Cloud SDK 包含下列與 Dataflow 相關的運算子：


- [`DataflowFlexTemplateJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#preview.dataflow.DataflowFlexTemplateJobOp)
- [`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp)

<br />

### Managed Service for Apache Spark 元件

Google Cloud SDK 包含下列與 Managed Service for Apache Spark 相關的運算子：


- [`DataprocPySparkBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocPySparkBatchOp)
- [`DataprocSparkBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocSparkBatchOp)
- [`DataprocSparkRBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocSparkRBatchOp)
- [`DataprocSparkSqlBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocSparkSqlBatchOp)

<br />

### 資料集元件

Google Cloud SDK 包含下列用於 AutoML `dataset` 資源管理的運算子：


- [`GetVertexDatasetOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.GetVertexDatasetOp)
- [`ImageDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.ImageDatasetCreateOp)
- [`ImageDatasetExportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.ImageDatasetExportDataOp)
- [`ImageDatasetImportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.ImageDatasetImportDataOp)
- [`TabularDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TabularDatasetCreateOp)
- [`TabularDatasetExportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TabularDatasetExportDataOp)
- [`TextDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TextDatasetCreateOp)
- [`TextDatasetExportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TextDatasetExportDataOp)
- [`TextDatasetImportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TextDatasetImportDataOp)
- [`TimeSeriesDatasetCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TimeSeriesDatasetCreateOp)
- [`TimeSeriesDatasetExportDataOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataset.html#v1.dataset.TimeSeriesDatasetExportDataOp)

<br />

### 端點元件

Google Cloud SDK 包含下列與模型服務端點相關的運算子：


- [`EndpointCreateOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.EndpointCreateOp)
- [`EndpointDeleteOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.EndpointDeleteOp)
- [`ModelDeployOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.ModelDeployOp)
- [`ModelUndeployOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/endpoint.html#v1.endpoint.ModelUndeployOp)

<br />

### 預測元件

Google Cloud SDK 包含下列與預測相關的運算子：


- [`ForecastingPrepareDataForTrainOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/forecasting.html#v1.forecasting.ForecastingPrepareDataForTrainOp)
- [`ForecastingPreprocessingOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/forecasting.html#v1.forecasting.ForecastingPreprocessingOp)
- [`ForecastingValidationOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/forecasting.html#v1.forecasting.ForecastingValidationOp)

<br />

### 超參數調校元件

Google Cloud SDK 包含下列與超參數調校工作相關的運算子：


- [`HyperparameterTuningJobRunOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/hyperparameter_tuning_job.html#v1.hyperparameter_tuning_job.HyperparameterTuningJobRunOp)

<br />

### 模型元件

Google Cloud SDK 包含下列運算子，可透過 Gemini Enterprise Agent Platform Model Registry 管理模型：


- [`ModelDeleteOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelDeleteOp)
- [`ModelExportOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelExportOp)
- [`ModelUploadOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelUploadOp)

<br />

### 模型評估元件

Google Cloud SDK 包含下列與模型評估相關的運算子：


- [`ModelEvaluationClassificationOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model_evaluation.html#v1.model_evaluation.ModelEvaluationClassificationOp)
- [`ModelEvaluationForecastingOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model_evaluation.html#v1.model_evaluation.ModelEvaluationForecastingOp)
- [`ModelEvaluationRegressionOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model_evaluation.html#v1.model_evaluation.ModelEvaluationRegressionOp)

<br />

### 電子郵件通知元件

Google Cloud SDK 包含下列用於管理電子郵件通知的運算子：


- [`VertexNotificationEmailOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/vertex_notification_email.html#v1.vertex_notification_email.VertexNotificationEmailOp)

<br />

### 等待資源相關元件

Google Cloud SDK 包含下列與等待資源建立相關的運算子：


- [`WaitGcpResourcesOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/wait_gcp_resources.html#v1.wait_gcp_resources.WaitGcpResourcesOp)

<br />

## 預覽元件

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

處於預覽階段的 Google Cloud Pipeline Components 位於 Google Cloud Pipeline Components SDK 的 `preview` 命名空間。

### AutoML 元件

#### AutoML 預測元件

Google Cloud SDK 包含下列與 AutoML 預測相關的預覽運算子：


- [`ForecastingEnsembleOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/forecasting.html#preview.automl.forecasting.ForecastingEnsembleOp)
- [`ForecastingStage1TunerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/forecasting.html#preview.automl.forecasting.ForecastingStage1TunerOp)
- [`ForecastingStage2TunerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/forecasting.html#preview.automl.forecasting.ForecastingStage2TunerOp)

<br />

#### AutoML 表格元件

Google Cloud SDK 包含下列與 AutoML 表格相關的預覽運算子：


- [`AutoFeatureEngineeringOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/tabular.html#preview.automl.tabular.AutoFeatureEngineeringOp)
- [`DistillationStageFeatureTransformEngineOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/tabular.html#preview.automl.tabular.DistillationStageFeatureTransformEngineOp)
- [`FeatureSelectionOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/tabular.html#preview.automl.tabular.FeatureSelectionOp)
- [`FeatureTransformEngineOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/tabular.html#preview.automl.tabular.FeatureTransformEngineOp)
- [`WideAndDeepHyperparameterTuningJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/tabular.html#preview.automl.tabular.WideAndDeepHyperparameterTuningJobOp)
- [`WideAndDeepTrainerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/tabular.html#preview.automl.tabular.WideAndDeepTrainerOp)
- [`XGBoostHyperparameterTuningJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/tabular.html#preview.automl.tabular.XGBoostHyperparameterTuningJobOp)
- [`XGBoostTrainerOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/automl/tabular.html#preview.automl.tabular.XGBoostTrainerOp)

<br />

### 自訂工作元件

Google Cloud SDK 包含下列預覽運算子，可將 KFP 元件做為 Gemini Enterprise API 自訂訓練工作執行：


- [`CustomTrainingJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/custom_job.html#preview.custom_job.CustomTrainingJobOp)

<br />

### Dataflow 元件

Google Cloud SDK 包含下列與 Dataflow 相關的預覽運算子：


- [`DataflowFlexTemplateJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/dataflow.html#preview.dataflow.DataflowFlexTemplateJobOp)

<br />

### 大型語言模型 (LLM) 元件

Google Cloud SDK 包含下列與 LLM 相關的預覽運算子：


- [`infer_pipeline`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/llm.html#preview.llm.infer_pipeline)
- [`rlhf_pipeline`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/llm.html#preview.llm.rlhf_pipeline)

<br />

### 模型評估元件

Google Cloud SDK 包含下列與模型評估相關的預覽運算子：


- [`DetectDataBiasOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/model_evaluation.html#preview.model_evaluation.DetectDataBiasOp)
- [`DetectModelBiasOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/model_evaluation.html#preview.model_evaluation.DetectModelBiasOp)
- [`ModelEvaluationFeatureAttributionOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/preview/model_evaluation.html#preview.model_evaluation.ModelEvaluationFeatureAttributionOp)

<br />

## 後續步驟

- 如要瞭解特定 Google Cloud Pipeline Components 的資訊，請參閱下列參考頁面：

  - [Dataflow 元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/dataflow-component.md.txt)

  - [Managed Service for Apache Spark 元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/dataproc-component.md.txt)

  - [CustomJob 元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/customjob-component.md.txt)

  - [批次預測元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/batchprediction-component.md.txt)

  - [模型與端點元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-endpoint-component.md.txt)

  - [模型評估元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-evaluation-component.md.txt)

  - [Gemini Enterprise Agent Platform (aiplatform) AutoML 元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/vertex-automl-component.md.txt)