---
title: "BigQuery ML 元件"
original_title: "Bigqueryml Component"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/bigqueryml-component"
lastmod: "2026-11-20T00:25:16+00:00"
---

BigQuery ML 元件會協調與 BigQuery ML 操作相關的工作。請參閱 [BigQuery ML 文件](https://docs.cloud.google.com/bigquery/docs/bqml-introduction.md.txt)。

## BigQuery ML 運算子

Google Cloud SDK 包含下列與
BigQuery ML 資源相關的運算子：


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

## API 參考

- 如需元件參考資料，請參閱
  [BigQuery ML 元件的 Google Cloud SDK 參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/bigquery.html)。

- [BigQuery ML API 參考資料](https://docs.cloud.google.com/bigquery/docs/reference/rest.md.txt)

## 教學課程

- [開始使用 BigQuery ML 管道元件](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/ml_ops/stage3/get_started_with_bqml_pipeline_components.ipynb)
- [訓練及評估需求預測模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/pipelines/google_cloud_pipeline_components_bqml_pipeline_demand_forecasting.ipynb)

## 版本記錄與版本資訊

如要進一步瞭解 Google Cloud Pipeline Components SDK 的版本記錄與變更，請參閱 [Google Cloud Pipeline Components SDK 版本資訊](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

## 技術支援聯絡方式

如有任何問題，請聯絡
[bqml-feedback@google.com](mailto: bqml-feedback@google.com)。
