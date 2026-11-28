---
title: "使用模型評估"
original_title: "Using Model Evaluation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/using-model-evaluation"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何使用 Gemini Enterprise Agent Platform 評估模型。總覽請參閱 [Agent Platform 中的模型評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction.md.txt)。

## 事前準備

1. 依照[設定專案與開發環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment.md.txt)中的步驟操作。此外，請啟用下列服務：

   - [Compute Engine API](https://console.cloud.google.com/apis/enableflow?apiid=compute.googleapis.com)
   - [Dataflow API](https://console.cloud.google.com/apis/enableflow?apiid=dataflow.googleapis.com)
2. Agent Platform 可以評估透過 AutoML 或自訂訓練所訓練的模型。若要使用 Google Cloud 主控台指南，您應先備妥一個已訓練模型，並將其[匯入 Gemini Enterprise Agent Platform Model Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model)。

3. 將測試資料集上傳至 [BigQuery](https://docs.cloud.google.com/bigquery/docs/loading-data.md.txt) 或 [Cloud Storage](https://docs.cloud.google.com/storage/docs/uploading-objects.md.txt)。測試資料集應包含真實值（ground truth），也就是推論預期的實際結果。請取得檔案連結或資料集 ID。

4. 備妥一份[批次推論輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)，形式為 BigQuery 資料表或 Cloud Storage URI。

5. 確認您的[預設 Compute Engine 服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)具有下列 [IAM 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/iam-permissions.md.txt)：

   - Agent Platform Administrator (`roles/aiplatform.admin`)
   - Vertex AI Service Agent (`roles/aiplatform.serviceAgent`)
   - Storage Object Admin (`roles/storage.objectAdmin`)
   - Dataflow Worker (`roles/dataflow.worker`)
   - BigQuery Data Editor (`roles/bigquery.dataEditor`)（只有在您以 BigQuery 資料表形式提供資料時才需要）

## 建立評估

### Console

1. 在 Google Cloud 主控台中，前往 Gemini Enterprise Agent Platform Models 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 按一下您要評估的模型名稱。

3. 按一下該模型的版本號碼。

4. 在 **Evaluate** 分頁中，按一下 **Create Evaluation**。

5. 輸入 **Evaluation name**。

6. 選取 **Objective**，例如分類或迴歸。

7. 輸入 **Evaluation target column name**，這是訓練資料中模型要預測的資料欄。

8. 在 **Select source** 中，選取測試資料集的來源。

   1. 若為 **BigQuery table**，請輸入 **BigQuery path**。

   2. 若為 **File on Cloud Storage**，請輸入 **Cloud Storage path**。

9. 在 **Batch prediction output** 中，選取輸出格式。

   1. 輸入 BigQuery 路徑或 Cloud Storage URI。
10. 按一下 **Start Evaluation**。

### Python

如需在 Gemini Enterprise Agent Platform Pipelines 中查看 Agent Platform API 模型評估工作流程，請參閱下列模型類型的範例筆記本：

- [AutoML 表格分類](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_classification_model_evaluation.ipynb)

- [AutoML 表格迴歸](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_regression_model_evaluation.ipynb)

- [自訂表格分類](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_classification_model_evaluation.ipynb)

- [自訂表格迴歸](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_regression_model_evaluation.ipynb)

### Python SDK

用於透過 Agent Platform 評估模型的 SDK 處於 Experimental 階段。如需申請存取權，請聯絡您的 Google Cloud 客戶經理。

模型評估工作完成時，Agent Platform 會自動寄送電子郵件通知。

## 查看評估指標

> [!NOTE]
> **注意：**對於已註冊到 Model Registry 的 [BigQuery ML 模型](https://docs.cloud.google.com/bigquery/docs/model_eval)，Gemini Enterprise Agent Platform 只會顯示迴歸與二元分類模型的評估指標。

### Console

1. 在 Google Cloud 主控台中，前往 Gemini Enterprise Agent Platform Models 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 前往該模型版本。

3. 在 **Evaluate** 分頁中查看指標。

### Python

如需在 Gemini Enterprise Agent Platform Pipelines 中查看 Agent Platform API 模型評估工作流程，請參閱下列模型類型的範例筆記本：

- [AutoML 表格分類](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_classification_model_evaluation.ipynb)

- [AutoML 表格迴歸](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_regression_model_evaluation.ipynb)

- [自訂表格分類](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_classification_model_evaluation.ipynb)

- [自訂表格迴歸](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_regression_model_evaluation.ipynb)

### Python SDK

用於透過 Agent Platform 評估模型的 SDK 處於 Experimental 階段。如需註冊 Experimental，請填寫[註冊表單](https://docs.google.com/forms/d/159DJxDx8cQpsjwsNkS7j-qCwsz2uTDVwVQPv4ZfWM50/viewform?edit_requested=true)。

## 比較評估指標

您可以跨不同模型、模型版本與評估工作比較評估結果。如需模型版本管理的詳細資訊，請參閱 [Model Registry 中的版本管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning)。

您只能比較相同類型的模型，例如分類、迴歸或預測。比較不同模型時，所有模型版本都必須是相同類型。

一次最多只能比較 5 個評估。

1. 在 Google Cloud 主控台中前往 Gemini Enterprise Agent Platform Model Registry：

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 前往您的模型或模型版本：

   - 若要在 **Models** 頁面跨不同模型比較，請勾選您要比較的模型名稱旁的核取方塊。

   - 若要跨不同模型版本比較：

     1. 在 **Models** 頁面按一下模型名稱，開啟模型版本清單。

     2. 勾選您要比較的版本旁的核取方塊。

   - 若要跨同一模型版本的不同評估工作比較：

     1. 在 **Models** 頁面按一下模型名稱，開啟模型版本清單。

     2. 按一下版本號碼。

     3. 勾選您要比較的評估工作旁的核取方塊。

3. 按一下 **Compare**。

## 後續步驟

- 瞭解如何[評估模型的公平性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/intro-evaluation-fairness.md.txt)。
