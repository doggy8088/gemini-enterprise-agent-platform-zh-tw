---
title: "批次預測元件"
original_title: "Batchprediction Component"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/batchprediction-component"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!NOTE]
> 如要瞭解詳情，
> 請在下列任一環境中執行「Learn how to use prebuilt Pipeline Components to train a custom model」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fcustom_model_training_and_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb)

`BatchPredictionJob` 資源可讓您執行非同步預測請求。直接從 `model` 資源請求批次預測。您不需要將模型部署到 `endpoint`。對於同時支援批次預測與線上預測的資料類型，您可以使用批次預測。當您不需要立即取得回應，並想透過單一請求處理累積的資料時，這種做法相當實用。

如要進行批次預測，請指定輸入來源與輸出位置，讓 Gemini Enterprise Agent Platform 存放預測結果。輸入與輸出取決於您使用的 `model` 類型。例如，AutoML 圖片模型類型的批次預測需要一個輸入
[JSON Lines](https://jsonlines.org/)
檔案，以及用來存放輸出的 Cloud Storage 值區名稱。如需進一步瞭解批次預測，請參閱
[取得批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)。

您可以使用 [`ModelBatchPredictOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/batch_predict_job.html#v1.batch_predict_job.ModelBatchPredictOp) 元件，透過 Gemini Enterprise Agent Platform Pipelines 存取這項資源。

## API 參考

- 如需元件參考資料，請參閱[批次預測元件的 Google Cloud SDK 參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/batch_predict_job.html)。
- 如需 Agent Platform API 參考資料，請參閱 [`BatchPredictionJob` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt)頁面。

## 教學課程

- [使用預建 Google Cloud Pipeline Components 進行自訂訓練](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb)

### 版本記錄與版本資訊

如要進一步瞭解 Google Cloud Pipeline Components SDK 的版本記錄與變更，請參閱 [Google Cloud Pipeline Components SDK 版本資訊](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

### 技術支援聯絡方式

如有任何問題，請聯絡
[kubeflow-pipelines-components@google.com](mailto: kubeflow-pipelines-components@google.com)。
