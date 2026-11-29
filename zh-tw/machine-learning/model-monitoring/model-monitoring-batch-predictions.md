---
title: "使用 Model Monitoring 進行批次推論"
original_title: "Model Monitoring batch predictions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/model-monitoring-batch-predictions"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is covered by the
> [Pre-GA Offerings Terms](https://cloud.google.com/terms/service-terms#1) of the Google Cloud
> Terms of Service. For this feature, you can process personal data
> as outlined in the [Data Processing Security Terms](https://cloud.google.com/terms/data-processing-terms),
> subject to the restrictions described in the [Google Cloud Terms of Service](https://cloud.google.com/terms/).
> Pre-GA products and features might have limited support, and changes to
> pre-GA products and features might not be compatible with other pre-GA versions.
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本頁說明如何設定[批次推論工作請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)，使其包含一次性的 Model Monitoring 分析。對於批次推論，Model Monitoring 支援類別型與數值型輸入特徵的特徵偏斜偵測。

若要建立含有 Model Monitoring 偏斜分析的批次推論工作，您必須在請求中同時納入批次推論輸入資料與模型的原始訓練資料。只有在建立新的批次推論工作時，才能加入 Model Monitoring 分析。

如需進一步瞭解偏斜，請參閱 [Model Monitoring 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview)。

如需設定 Model Monitoring 以用於線上（即時）推論的操作說明，請參閱[使用 Model Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring)。

## 必要條件

若要將 Model Monitoring 用於批次推論，請完成下列事項：

1. 在 Gemini Enterprise Agent Platform Model Registry 中備妥一個模型，其類型為[表格型 AutoML](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview)或表格型[自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)。

2. 將訓練資料上傳至 [Cloud Storage](https://docs.cloud.google.com/storage/docs/uploading-objects.md.txt) 或 [BigQuery](https://docs.cloud.google.com/bigquery/docs/loading-data.md.txt)，並取得該資料的 URI 連結。

   - 對於使用 AutoML 訓練的模型，您可以改用訓練資料集的[資料集 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/export-metadata-annotations.md.txt#export_a_dataset_using_the_or_the_api)。
3. Model Monitoring 會將訓練資料與批次推論輸出進行比較。請確認訓練資料與批次推論輸出使用受支援的檔案格式：

   | 模型類型 | 訓練資料 | 批次推論輸出 |
   |---|---|---|
   | 自訂訓練 | CSV、JSONL、BigQuery、`TfRecord(tf.train.Example)` | JSONL |
   | 表格型 AutoML | CSV、JSONL、BigQuery、`TfRecord(tf.train.Example)` | CSV、JSONL、BigQuery、`TfRecord(Protobuf.Value)` |

4. 選用：對於自訂訓練模型，請將模型的[結構描述](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/schemas.md.txt#parse-batch-schemas)上傳至 Cloud Storage。Model Monitoring 需要結構描述才能計算偏斜偵測的基準分佈。

## 請求批次推論

您可以使用下列方法，將 Model Monitoring 設定加入批次推論工作：

### Console

請依下列操作說明，提出已啟用 Model Monitoring 的批次推論請求：

- [表格型 AutoML 分類與迴歸](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions.md.txt#make-batch-request)

- [表格型 AutoML 預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions.md.txt#make_a_batch_prediction_request_to_your_model)

- [表格型自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)

### REST API

請依下列操作說明，使用 REST API 提出批次推論請求：

- [表格型 AutoML 分類與迴歸](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions.md.txt#make-batch-request)

- [表格型 AutoML 預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions.md.txt#make_a_batch_prediction_request_to_your_model)

- [表格型自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)

建立批次推論請求時，請將下列 Model Monitoring 設定加入請求 JSON 主體：

```
"modelMonitoringConfig": {
 "alertConfig": {
   "emailAlertConfig": {
     "userEmails": "EMAIL_ADDRESS"
   },
  "notificationChannels": [NOTIFICATION_CHANNELS]
 },
 "objectiveConfigs": [
   {
     "trainingDataset": {
       "dataFormat": "csv",
       "gcsSource": {
         "uris": [
           "TRAINING_DATASET"
         ]
       }
     },
     "trainingPredictionSkewDetectionConfig": {
       "skewThresholds": {
         "FEATURE_1": {
           "value": VALUE_1
         },
         "FEATURE_2": {
           "value": VALUE_2
         }
       }
     }
   }
 ]
}
```

其中：

- <var translate="no">EMAIL_ADDRESS</var> 是您希望接收 Model Monitoring 快訊的電子郵件地址。例如 `example@example.com`。

- <var translate="no">NOTIFICATION_CHANNELS</var>：您希望接收 Model Monitoring 快訊的 [Cloud Monitoring 通知管道](https://docs.cloud.google.com/monitoring/support/notification-options.md.txt)清單。請使用通知管道的資源名稱，您可以透過[列出專案中的通知管道](https://docs.cloud.google.com/monitoring/alerts/using-channels-api#api-list-channels)取得這些名稱。例如 `"projects/my-project/notificationChannels/1355376463305411567",
  "projects/my-project/notificationChannels/1355376463305411568"`。

- <var translate="no">TRAINING_DATASET</var> 是儲存在 Cloud Storage 中的訓練資料集連結。

  - 若要使用 BigQuery 訓練資料集的連結，請將 `gcsSource` 欄位替換為下列內容：

  ```
  "bigquerySource": {
      {
        "inputUri": "TRAINING_DATASET"
      }
   }
  ```
  - 若要使用 AutoML 模型的連結，請將 `gcsSource` 欄位替換為下列內容：

  ```
  "dataset": "TRAINING_DATASET"
  ```
- <var translate="no">FEATURE_1</var>:<var translate="no">VALUE_1</var> 與 <var translate="no">FEATURE_2</var>:<var translate="no">VALUE_2</var> 是您要監控的每個特徵的快訊閾值。例如，若您指定 `Age=0.4`，當 `Age` 特徵的輸入分佈與基準分佈之間的[統計距離](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview#stat-distance)超過 0.4 時，Model Monitoring 就會記錄快訊。根據預設，系統會監控每個類別型與數值型特徵，閾值為 0.3。

如需進一步瞭解 Model Monitoring 設定，請參閱[監控工作參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs.md.txt)。

### Python

請參閱[範例筆記本](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/batch_prediction_model_monitoring.ipynb)，瞭解如何為自訂表格模型執行含有 Model Monitoring 的批次推論工作。

<br />

Model Monitoring 會自動透過電子郵件通知您工作更新與快訊。

## 存取偏斜指標

您可以使用下列方法存取批次推論工作的偏斜指標：

### Console（直方圖）

使用 Google Cloud console 查看每個受監控特徵的特徵分佈直方圖，並瞭解哪些變化導致了偏斜：

1. 前往「Batch predictions」頁面：

   [前往 Batch predictions](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 在「Batch predictions」頁面中，點按您要分析的批次推論工作。

3. 點按「Model Monitoring Alerts」分頁，查看模型輸入特徵清單以及相關資訊，例如每個特徵的快訊閾值。

4. 若要分析某個特徵，請點按該特徵的名稱。頁面會顯示該特徵的特徵分佈直方圖。

   將資料分佈視覺化為直方圖，可讓您快速聚焦於資料中發生的變化。之後，您可能會決定調整特徵產生管線或重新訓練模型。

   ![顯示輸入資料分佈與訓練資料分佈的直方圖範例，用於偏斜偵測。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-monitoring/images/skew_detection_distribution_bp.png)

### Console（JSON 檔案）

使用 Google Cloud console 以 JSON 格式存取指標：

1. 前往「Batch predictions」頁面：

   [前往 Batch predictions](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 點按批次推論監控工作的名稱。

3. 點按「Monitoring properties」分頁。

4. 點按「Monitoring output directory」連結，該連結會將您導向 Cloud Storage 值區。

5. 點按 **`metrics/`** 資料夾。

6. 點按 **`skew/`** 資料夾。

7. 點按 `feature_skew.json` 檔案，該檔案會將您導向「Object details」頁面。

8. 使用下列任一方式開啟 JSON 檔案：

- 點按「Download」，然後在本機文字編輯器中開啟檔案。

- 使用 **gsutil URI** 路徑，在 Cloud Shell 或本機終端機中執行 `gcloud storage cat gsutil_URI`。

`feature_skew.json` 檔案包含一個字典，其中鍵為特徵名稱，值為特徵偏斜。例如：

```
{
  "cnt_ad_reward": 0.670936,
  "cnt_challenge_a_friend": 0.737924,
  "cnt_completed_5_levels": 0.549467,
  "month": 0.293332,
  "operating_system": 0.05758,
  "user_pseudo_id": 0.1
}
```

### Python

請參閱[範例筆記本](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/batch_prediction_model_monitoring.ipynb)，瞭解如何在執行含有 Model Monitoring 的批次推論工作後，為自訂表格模型存取偏斜指標。

## 偵錯批次推論監控失敗

如果批次推論監控工作失敗，您可以在 Google Cloud console 中找到偵錯記錄檔：

1. 前往「Batch predictions」頁面。

   [前往 Batch predictions](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 點按失敗的批次推論監控工作的名稱。

3. 點按「Monitoring properties」分頁。

4. 點按「Monitoring output directory」連結，該連結會將您導向 Cloud Storage 值區。

5. 點按 **`logs/`** 資料夾。

6. 點按任一 `.INFO` 檔案，該檔案會將您導向「Object details」頁面。

7. 使用下列任一方式開啟記錄檔：

   - 點按「Download」，然後在本機文字編輯器中開啟檔案。

   - 使用 **gsutil URI** 路徑，在 Cloud Shell 或本機終端機中執行 `gcloud storage cat gsutil_URI`。

## 筆記本教學課程

透過下列端對端教學課程，進一步瞭解如何使用 Model Monitoring 取得模型的視覺化呈現與統計資料。

### AutoML

- [Model Monitoring 適用於 AutoML 表格模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/get_started_with_model_monitoring_automl.ipynb)
- [Model Monitoring 適用於 AutoML 圖片模型的批次預測](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/get_started_with_model_monitoring_automl_image_batch.ipynb)
- [Model Monitoring 適用於 AutoML 圖片模型的線上預測](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/get_started_with_model_monitoring_automl_image_online.ipynb)

### 自訂

- [Model Monitoring 適用於自訂表格模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/get_started_with_model_monitoring_custom.ipynb)
- [Model Monitoring 適用於使用 TensorFlow Serving 容器的自訂表格模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/get_started_with_model_monitoring_custom_tf_serving.ipynb)

### XGBoost 模型

- [Gemini Enterprise Agent Platform Model Monitoring 適用於 XGBoost 模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/get_started_with_model_monitoring_xgboost.ipynb)

### Vertex Explainable AI 特徵歸因

- [Gemini Enterprise Agent Platform Model Monitoring 搭配 Explainable AI 特徵歸因](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)

### 批次推論

- [Gemini Enterprise Agent Platform 批次預測搭配 Model Monitoring](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/batch_prediction_model_monitoring.ipynb)

### 表格模型的設定

- [Gemini Enterprise Agent Platform Model Monitoring 適用於表格模型的設定](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/get_started_with_model_monitoring_setup.ipynb)

## 接下來

- 瞭解如何使用 [Model Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring.md.txt)。
- 瞭解 Model Monitoring 如何[計算訓練—服務偏斜與推論漂移](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview)。
