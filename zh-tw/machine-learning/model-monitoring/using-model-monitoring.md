---
title: "使用模型監控"
original_title: "Using model monitoring"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> 如需深入瞭解，請在下列其中一個環境中執行「Use Gemini Enterprise Agent Platform Model Monitoring to detect drift and training-prediction skew.」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_monitoring%2Fmodel_monitoring.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_monitoring/model_monitoring.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)

本頁說明如何為部署到線上預測端點的模型建立、管理模型監控工作，以及解讀監控結果。Gemini Enterprise Agent Platform 模型監控支援對類別與數值輸入特徵進行特徵偏斜與漂移偵測。

當模型在正式環境中部署並啟用模型監控後，傳入的預測請求會記錄在您 Google Cloud 專案中的 BigQuery 資料表中。記錄的請求所包含的輸入特徵值隨後會接受偏斜或漂移分析。

如果您提供模型的原始訓練資料集，就可以啟用偏斜偵測；否則，您應該啟用漂移偵測。如需更多資訊，請參閱[Gemini Enterprise Agent Platform 模型監控簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt)。

## 必要條件

若要使用模型監控，請完成下列事項：

1. 在 Agent Platform 中有可用的模型，該模型必須是[表格 AutoML](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview)或匯入的表格[自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)類型。

   - 如果您使用的是現有端點，請確認端點下部署的所有模型都是表格 AutoML 或匯入的自訂訓練類型。
2. 如果您要啟用偏斜偵測，請將訓練資料上傳到 [Cloud Storage](https://docs.cloud.google.com/storage/docs/uploading-objects.md.txt) 或 [BigQuery](https://docs.cloud.google.com/bigquery/docs/loading-data.md.txt)，並取得該資料的 URI 連結。對於漂移偵測，不需要訓練資料。

3. 選用：對於自訂訓練模型，請將模型的[分析執行個體結構描述](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/schemas)上傳到 Cloud Storage。模型監控需要結構描述才能開始監控程序並計算偏斜偵測的基準分佈。如果您在建立工作時沒有提供結構描述，工作會維持在待處理狀態，直到模型監控可以從模型收到的前 1000 個預測請求自動解析結構描述為止。

## 建立模型監控工作

若要設定偏斜偵測或漂移偵測，請建立模型部署監控工作：

### Console

若要使用 Google Cloud console 建立模型部署監控工作，請建立端點：

> [!NOTE]
> **注意：**若要為現有端點啟用模型監控，請[編輯端點的設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring#update-model-monitoring-job)。

1. 在 Google Cloud console 中，前往 **Agent Platform Endpoints** 頁面。

   [前往端點](https://console.cloud.google.com/agent-platform/endpoints/)
2. 按一下**建立端點**。

3. 在**新端點**窗格中，為端點命名並設定區域。

4. 按一下**繼續**。

5. 在**模型名稱**欄位中，選取匯入的自訂訓練模型或表格 AutoML 模型。

6. 在**版本**欄位中，選取模型的版本。

7. 按一下**繼續**。

8. 在**模型監控**窗格中，確認**為此端點啟用模型監控**已切換為開啟。您設定的任何監控設定都適用於部署到該端點的所有模型。

9. 輸入**監控工作顯示名稱**。

10. 輸入**監控時間範圍長度**。

11. 在**通知電子郵件**中，輸入一或多個以半形逗號分隔的電子郵件地址，以便在模型超出警示閾值時接收警示。

12. （選用）在**通知管道**中，加入 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/support/notification-options.md.txt) 管道，以便在模型超出警示閾值時接收警示。您可以選取現有的 Cloud Monitoring 管道，或按一下**管理通知管道**來建立新的管道。Console 支援 PagerDuty、Slack 和 Pub/Sub 通知管道。

13. 輸入**取樣率**。

14. 選用：輸入**預測輸入結構描述**和**分析輸入結構描述**。

15. 按一下**繼續**。**監控目標**窗格隨即開啟，提供偏斜或漂移偵測選項：

    ### 偏斜偵測

    1. 選取**訓練-推論偏斜偵測**。
    2. 在**訓練資料來源**下方，提供訓練資料來源。
    3. 在**目標欄位**下方，輸入訓練資料中模型要預測的欄位名稱。這個欄位會從監控分析中排除。
    4. 選用：在**警示閾值**下方，指定觸發警示的閾值。如需瞭解如何設定閾值格式，請將指標懸停在說明圖示上。
    5. 按一下**建立**。

    ### 漂移偵測

    1. 選取**預測漂移偵測**。
    2. 選用：在**警示閾值**下方，指定觸發警示的閾值。如需瞭解如何設定閾值格式，請將指標懸停在說明圖示上。
    3. 按一下**建立**。

### gcloud

若要使用 gcloud CLI 建立模型部署監控工作，請先將模型部署到端點：

- [將模型部署到端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-online-predictions.md.txt#deploy-model)。

- [部署自訂表格模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。

監控工作設定適用於端點下所有已部署的模型。

執行 [`gcloud ai model-monitoring-jobs create`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-monitoring-jobs/create.md.txt) 指令。

```
gcloud ai model-monitoring-jobs create \
  --project=PROJECT_ID \
  --region=REGION \
  --display-name=MONITORING_JOB_NAME \
  --emails=EMAIL_ADDRESS_1,EMAIL_ADDRESS_2 \
  --endpoint=ENDPOINT_ID \
  [--feature-thresholds=FEATURE_1=THRESHOLD_1, FEATURE_2=THRESHOLD_2] \
  [--prediction-sampling-rate=SAMPLING_RATE] \
  [--monitoring-frequency=MONITORING_FREQUENCY] \
  [--analysis-instance-schema=ANALYSIS_INSTANCE_SCHEMA] \
  --target-field=TARGET_FIELD \
  --bigquery-uri=BIGQUERY_URI
```

其中：

- <var translate="no">PROJECT_ID</var> 是您的 Google Cloud 專案 ID。例如，`my-project`。

- <var translate="no">REGION</var> 是監控工作的位置。例如，`us-central1`。

- <var translate="no">MONITORING_JOB_NAME</var> 是監控工作的名稱。例如，`my-job`。

- <var translate="no">EMAIL_ADDRESS</var> 是您想接收模型監控警示的電子郵件地址。例如，`example@example.com`。

- <var translate="no">ENDPOINT_ID</var> 是模型部署所在的端點 ID。例如，`1234567890987654321`。

- 選用：<var translate="no">FEATURE_1=THRESHOLD_1</var> 是您想監控的每個特徵的警示閾值。例如，如果您指定 `Age=0.4`，當 `Age` 特徵的輸入分佈與基準分佈之間的[統計距離](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview#stat-distance)超過 0.4 時，模型監控會記錄警示。根據預設，每個類別與數值特徵都會以 0.3 的閾值進行監控。

- 選用：<var translate="no">SAMPLING_RATE</var> 是您想記錄的傳入預測請求比例。例如，`0.5`。如果未指定，模型監控會記錄所有預測請求。

- 選用：<var translate="no">MONITORING_FREQUENCY</var> 是您希望監控工作針對最近記錄的輸入執行的頻率。最小粒度為 1 小時。預設值為 24 小時。例如，`2`。

- 選用：<var translate="no">ANALYSIS_INSTANCE_SCHEMA</var> 是描述輸入資料格式的結構描述檔案的 Cloud Storage URI。例如，`gs://test-bucket/schema.yaml`。

- （僅偏斜偵測需要）<var translate="no">TARGET_FIELD</var> 是模型要預測的欄位。這個欄位會從監控分析中排除。例如，`housing-price`。

- （僅偏斜偵測需要）<var translate="no">BIGQUERY_URI</var> 是儲存在 BigQuery 中的訓練資料集的連結，使用下列格式：

  ```
  bq://\PROJECT.\DATASET.\TABLE
  ```

  例如，`bq://\my-project.\housing-data.\san-francisco`。

  您可以將 `bigquery-uri` 旗標替換為指向訓練資料集的其他連結：
  - 對於儲存在 Cloud Storage 值區中的 CSV 檔案，請使用 `--data-format=csv --gcs-uris=gs://BUCKET_NAME/OBJECT_NAME`。

  - 對於儲存在 Cloud Storage 值區中的 TFRecord 檔案，請使用 `--data-format=tf-record --gcs-uris=gs://BUCKET_NAME/OBJECT_NAME`。

  - 對於[表格 AutoML 代管資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/export-metadata-annotations.md.txt#exporting_a_dataset_using_the_or_the_api)，請使用 `--dataset=DATASET_ID`。

### Python SDK

如需瞭解完整的端對端模型監控 API 工作流程，請參閱[範例筆記本](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)。

### REST API

1. 如果您尚未這麼做，請將模型部署到端點。在模型部署說明的**取得端點 ID** 步驟中，請記下 JSON 回應中的 `deployedModels.id` 值，稍後會用到：

   - [部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-online-predictions.md.txt#deploy-model)。

   - [部署自訂表格模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。

2. 建立模型監控工作請求。下列說明示範如何為漂移偵測建立基本的監控工作。如需自訂 JSON 請求，請參閱[監控工作參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs.md.txt)。


   在使用下列任何請求資料之前，請先進行以下替換：
   - <var translate="no">PROJECT_ID</var>：是您的 Google Cloud 專案 ID。例如，`my-project`。
   - <var translate="no">LOCATION</var>：是監控工作的位置。例如，`us-central1`。
   - <var translate="no">MONITORING_JOB_NAME</var>：是監控工作的名稱。例如，`my-job`。
   - <var translate="no">PROJECT_NUMBER</var>：是您的 Google Cloud 專案編號。例如，`1234567890`。
   - <var translate="no">ENDPOINT_ID</var> 是模型部署所在的端點 ID。例如，`1234567890`。
   - <var translate="no">DEPLOYED_MODEL_ID</var>：是已部署模型的 ID。
   - <var translate="no">FEATURE</var>:<var scope="VALUE" translate="no">VALUE</var> 是您想監控的每個特徵的警示閾值。例如，如果您指定 `"Age": {"value": 0.4}`，當 `Age` 特徵的輸入分佈與基準分佈之間的[統計距離](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt#stat-distance)超過 0.4 時，模型監控會記錄警示。根據預設，每個類別與數值特徵都會以 0.3 的閾值進行監控。
   - <var translate="no">EMAIL_ADDRESS</var>：是您想接收模型監控警示的電子郵件地址。例如，`example@example.com`。
   - <var translate="no">NOTIFICATION_CHANNELS</var>：是一份 [Cloud Monitoring 通知管道](https://docs.cloud.google.com/monitoring/support/notification-options.md.txt)清單，您想在這些管道接收模型監控警示。請使用通知管道的資源名稱，您可以透過[列出專案中的通知管道](https://docs.cloud.google.com/monitoring/alerts/using-channels-api#api-list-channels)取得。例如，`"projects/my-project/notificationChannels/1355376463305411567",
     "projects/my-project/notificationChannels/1355376463305411568"`。
   - 選用：<var translate="no">ANALYSIS_INSTANCE_SCHEMA</var> 是描述輸入資料格式的結構描述檔案的 Cloud Storage URI。例如，`gs://test-bucket/schema.yaml`。


   請求 JSON 主體：

   ```
   {
     "displayName":"MONITORING_JOB_NAME",
     "endpoint":"projects/PROJECT_NUMBER/locations/LOCATION/endpoints/ENDPOINT_ID",
     "modelDeploymentMonitoringObjectiveConfigs": {
        "deployedModelId": "DEPLOYED_MODEL_ID",
        "objectiveConfig":  {
           "predictionDriftDetectionConfig": {
               "driftThresholds": {
                 "FEATURE_1": {
                   "value": VALUE_1
                  },
                 "FEATURE_2": {
                   "value": VALUE_2
                  }
               }
            },
         },
     },
     "loggingSamplingStrategy": {
        "randomSampleConfig":  {
           "sampleRate":  0.5,
        },
     },
     "modelDeploymentMonitoringScheduleConfig": {
        "monitorInterval": {
           "seconds": 3600,
        },
     },
     "modelMonitoringAlertConfig": {
        "emailAlertConfig": {
           "userEmails": ["EMAIL_ADDRESS"],
        },
        "notificationChannels": [NOTIFICATION_CHANNELS]
     },
     "analysisInstanceSchemaUri": ANALYSIS_INSTANCE_SCHEMA
   }
   ```

   若要傳送您的請求，請展開下列其中一個選項：

   #### curl（Linux、macOS 或 Cloud Shell）

   > [!NOTE]
   > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI；或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中。
   在終端機中執行下列指令，即可在目前目錄中建立或覆寫這個檔案：

   ```
   cat > request.json << 'EOF'
   {
     "displayName":"MONITORING_JOB_NAME",
     "endpoint":"projects/PROJECT_NUMBER/locations/LOCATION/endpoints/ENDPOINT_ID",
     "modelDeploymentMonitoringObjectiveConfigs": {
        "deployedModelId": "DEPLOYED_MODEL_ID",
        "objectiveConfig":  {
           "predictionDriftDetectionConfig": {
               "driftThresholds": {
                 "FEATURE_1": {
                   "value": VALUE_1
                  },
                 "FEATURE_2": {
                   "value": VALUE_2
                  }
               }
            },
         },
     },
     "loggingSamplingStrategy": {
        "randomSampleConfig":  {
           "sampleRate":  0.5,
        },
     },
     "modelDeploymentMonitoringScheduleConfig": {
        "monitorInterval": {
           "seconds": 3600,
        },
     },
     "modelMonitoringAlertConfig": {
        "emailAlertConfig": {
           "userEmails": ["EMAIL_ADDRESS"],
        },
        "notificationChannels": [NOTIFICATION_CHANNELS]
     },
     "analysisInstanceSchemaUri": ANALYSIS_INSTANCE_SCHEMA
   }
   EOF
   ```


   然後執行下列指令來傳送您的 REST 請求：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/modelDeploymentMonitoringJobs"
   ```

   #### PowerShell（Windows）

   > [!NOTE]
   > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中。
   在終端機中執行下列指令，即可在目前目錄中建立或覆寫這個檔案：

   ```
   @'
   {
     "displayName":"MONITORING_JOB_NAME",
     "endpoint":"projects/PROJECT_NUMBER/locations/LOCATION/endpoints/ENDPOINT_ID",
     "modelDeploymentMonitoringObjectiveConfigs": {
        "deployedModelId": "DEPLOYED_MODEL_ID",
        "objectiveConfig":  {
           "predictionDriftDetectionConfig": {
               "driftThresholds": {
                 "FEATURE_1": {
                   "value": VALUE_1
                  },
                 "FEATURE_2": {
                   "value": VALUE_2
                  }
               }
            },
         },
     },
     "loggingSamplingStrategy": {
        "randomSampleConfig":  {
           "sampleRate":  0.5,
        },
     },
     "modelDeploymentMonitoringScheduleConfig": {
        "monitorInterval": {
           "seconds": 3600,
        },
     },
     "modelMonitoringAlertConfig": {
        "emailAlertConfig": {
           "userEmails": ["EMAIL_ADDRESS"],
        },
        "notificationChannels": [NOTIFICATION_CHANNELS]
     },
     "analysisInstanceSchemaUri": ANALYSIS_INSTANCE_SCHEMA
   }
   '@  | Out-File -FilePath request.json -Encoding utf8
   ```


   然後執行下列指令來傳送您的 REST 請求：

   ```
   $cred = gcloud auth print-access-token
   $headers = @{ "Authorization" = "Bearer $cred" }

   Invoke-WebRequest `
       -Method POST `
       -Headers $headers `
       -ContentType: "application/json; charset=utf-8" `
       -InFile request.json `
       -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/modelDeploymentMonitoringJobs" | Select-Object -Expand Content
   ```

   您應該會收到類似下列內容的 JSON 回應：

   ```
   {
     "name": "projects/PROJECT_NUMBER/locations/LOCATION/modelDeploymentMonitoringJobs/MONITORING_JOB_NUMBER",
     ...
     "state": "JOB_STATE_PENDING",
     "scheduleState": "OFFLINE",
     ...
     "bigqueryTables": [
       {
         "logSource": "SERVING",
         "logType": "PREDICT",
         "bigqueryTablePath": "bq://PROJECT_ID.model_deployment_monitoring_8451189418714202112.serving_predict"
       }
     ],
     ...
   }
   ```

   <br />

建立監控工作後，模型監控會將傳入的預測請求記錄在產生的 BigQuery 資料表中，資料表名稱為 `PROJECT_ID.model_deployment_monitoring_ENDPOINT_ID.serving_predict`。如果已啟用[請求-回應記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging.md.txt#model-monitoring)，模型監控會將傳入的請求記錄在請求-回應記錄所使用的同一個 BigQuery 資料表中。

### （選用）為模型監控工作設定警示

您可以透過警示來監控及偵錯模型監控工作。模型監控會自動透過電子郵件通知您工作更新，但您也可以透過 Cloud Logging 和 Cloud Monitoring 通知管道來設定警示。

### 電子郵件

發生下列事件時，模型監控會向您在建立模型監控工作時指定的每個電子郵件地址傳送電子郵件通知：

- 每次設定偏斜或漂移偵測時。
- 每次更新現有模型監控工作設定時。
- 每次排程監控管線執行失敗時。

### Cloud Logging

若要為排程監控管線執行啟用記錄，請將 [`modelDeploymentMonitoringJobs`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs.md.txt) 設定中的 `enableMonitoringPipelineLogs` 欄位設為 `true`。設定監控工作時以及每次監控間隔，都會將偵錯記錄寫入 Cloud Logging。

偵錯記錄會以 `model_monitoring` 的記錄名稱寫入 Cloud Logging。例如：

```bash
logName="projects/model-monitoring-demo/logs/aiplatform.googleapis.com%2Fmodel_monitoring" resource.labels.model_deployment_monitoring_job=6680511704087920640
```

以下是一個工作進度記錄項目的範例：

```json
{
"insertId": "e2032791-acb9-4d0f-ac73-89a38788ccf3@a1",
"jsonPayload": {
  "@type": "type.googleapis.com/google.cloud.aiplatform.logging.ModelMonitoringPipelineLogEntry",
  "statusCode": {
    "message": "Scheduled model monitoring pipeline finished successfully for job projects/677687165274/locations/us-central1/modelDeploymentMonitoringJobs/6680511704087920640"
  },
  "modelDeploymentMonitoringJob": "projects/677687165274/locations/us-central1/modelDeploymentMonitoringJobs/6680511704087920640"
},
"resource": {
  "type": "aiplatform.googleapis.com/ModelDeploymentMonitoringJob",
  "labels": {
    "model_deployment_monitoring_job": "6680511704087920640",
    "location": "us-central1",
    "resource_container": "projects/677687165274"
  }
},
"timestamp": "2022-02-04T15:33:54.778883Z",
"severity": "INFO",
"logName": "projects/model-monitoring-demo/logs/staging-aiplatform.sandbox.googleapis.com%2Fmodel_monitoring",
"receiveTimestamp": "2022-02-04T15:33:56.343298321Z"
}
```

<br />

### 通知管道

每次排程監控管線執行失敗時，模型監控會向您在建立模型監控工作時指定的 Cloud Monitoring 通知管道傳送通知。

## 為特徵異常設定警示

當特徵的閾值被超出時，模型監控會偵測到異常。模型監控會自動透過電子郵件通知您偵測到的異常，但您也可以透過 Cloud Logging 和 Cloud Monitoring 通知管道來設定警示。

### 電子郵件

在每個監控間隔中，如果至少有一個特徵的閾值被超出，模型監控會向您在建立模型監控工作時指定的每個電子郵件地址傳送電子郵件警示。電子郵件訊息包含下列內容：

- 監控工作執行的時間。
- 出現偏斜或漂移的特徵名稱。
- 警示閾值以及記錄的統計距離量測值。

### Cloud Logging

若要啟用 Cloud Logging 警示，請將 [`ModelMonitoringAlertConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs.md.txt#ModelMonitoringAlertConfig) 設定中的 `enableLogging` 欄位設為 `true`。

在每個監控間隔中，如果至少有一個特徵的分佈超出該特徵的閾值，就會將異常記錄寫入 Cloud Logging。您可以將記錄轉發到 Cloud Logging 支援的任何服務，例如 Pub/Sub。

異常會以 `model_monitoring_anomaly` 的記錄名稱寫入 Cloud Logging。例如：

```bash
logName="projects/model-monitoring-demo/logs/aiplatform.googleapis.com%2Fmodel_monitoring_anomaly" resource.labels.model_deployment_monitoring_job=6680511704087920640
```

以下是一個異常記錄項目的範例：

```json
{
"insertId": "b0e9c0e9-0979-4aff-a5d3-4c0912469f9a@a1",
"jsonPayload": {
  "anomalyObjective": "RAW_FEATURE_SKEW",
  "endTime": "2022-02-03T19:00:00Z",
  "featureAnomalies": [
    {
      "featureDisplayName": "age",
      "deviation": 0.9,
      "threshold": 0.7
    },
    {
      "featureDisplayName": "education",
      "deviation": 0.6,
      "threshold": 0.3
    }
  ],
  "totalAnomaliesCount": 2,
  "@type": "type.googleapis.com/google.cloud.aiplatform.logging.ModelMonitoringAnomaliesLogEntry",
  "startTime": "2022-02-03T18:00:00Z",
  "modelDeploymentMonitoringJob": "projects/677687165274/locations/us-central1/modelDeploymentMonitoringJobs/6680511704087920640",
  "deployedModelId": "1645828169292316672"
},
"resource": {
  "type": "aiplatform.googleapis.com/ModelDeploymentMonitoringJob",
  "labels": {
    "model_deployment_monitoring_job": "6680511704087920640",
    "location": "us-central1",
    "resource_container": "projects/677687165274"
  }
},
"timestamp": "2022-02-03T19:00:00Z",
"severity": "WARNING",
"logName": "projects/model-monitoring-demo/logs/staging-aiplatform.sandbox.googleapis.com%2Fmodel_monitoring_anomaly",
"receiveTimestamp": "2022-02-03T19:59:52.121398388Z"
}
```

<br />

### 通知管道

在每個監控間隔中，如果至少有一個特徵的閾值被超出，模型監控會向您在建立模型監控工作時指定的 Cloud Monitoring 通知管道傳送警示。警示包含觸發警示的模型監控工作的相關資訊。

## 更新模型監控工作

您可以查看、更新、暫停及刪除模型監控工作。您必須先暫停工作，才能刪除它。

### Console

Google Cloud console 不支援暫停與刪除；請改用 gcloud CLI。

若要更新模型監控工作的參數：

1. 在 Google Cloud console 中，前往 **Agent Platform Endpoints** 頁面。

   [前往端點](https://console.cloud.google.com/agent-platform/endpoints/)
2. 按一下您要編輯的端點名稱。

3. 按一下**編輯設定**。

4. 在**編輯端點**窗格中，選取**模型監控**或**監控目標**。

   > [!NOTE]
   > **注意：**若要為現有端點啟用模型監控，請確認**為此端點啟用模型監控**已在**模型監控**下方切換為開啟。

5. 更新您要變更的欄位。

6. 按一下**更新**。

若要查看模型的指標、警示與監控屬性：

1. 在 Google Cloud console 中，前往 **Agent Platform Endpoints** 頁面。

   [前往端點](https://console.cloud.google.com/agent-platform/endpoints/)
2. 按一下端點名稱。

3. 在要查看的模型的**監控**欄位中，按一下**已啟用**。

### gcloud

執行下列指令：

```
gcloud ai model-monitoring-jobs COMMAND MONITORING_JOB_ID \
  --PARAMETER=VALUE --project=PROJECT_ID --region=LOCATION
```

其中：

- <var translate="no">COMMAND</var> 是您想對監控工作執行的指令。例如，`update`、`pause`、`resume` 或 `delete`。如需更多資訊，請參閱 [gcloud CLI 參考](https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-monitoring-jobs.md.txt)。

- <var translate="no">MONITORING_JOB_ID</var> 是監控工作的 ID。例如，`123456789`。您可以透過[擷取端點資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt#retrieve_the_endpoint_id)找到 ID，或在 Google Cloud console 中查看模型的**監控屬性**。ID 包含在監控工作資源名稱中，格式為 `projects/PROJECT_NUMBER/locations/LOCATION/modelDeploymentMonitoringJobs/MONITORING_JOB_ID`。

- （選用）<var translate="no">PARAMETER=VALUE</var> 是您想更新的參數。只有使用 `update` 指令時才需要這個旗標。例如，`monitoring-frequency=2`。如需可更新的參數清單，請參閱 [gcloud CLI 參考](https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-monitoring-jobs/update.md.txt)。

- <var translate="no">PROJECT_ID</var> 是您的 Google Cloud 專案 ID。例如，`my-project`。

- <var translate="no">LOCATION</var> 是監控工作的位置。例如，`us-central1`。

### REST API

### 暫停工作


在使用下列任何請求資料之前，請先進行以下替換：

- <var translate="no">PROJECT_NUMBER</var>：您的 Google Cloud 專案編號。例如，`1234567890`。
- <var translate="no">LOCATION</var>：監控工作的位置。例如，`us-central1`。
- <var translate="no">MONITORING_JOB_ID</var>：監控工作的 ID。例如，`0987654321`。

若要傳送您的請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI；或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/modelDeploymentMonitoringJobs/MONITORING_JOB_ID:pause"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/modelDeploymentMonitoringJobs/MONITORING_JOB_ID:pause" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{}
```

<br />

### 刪除工作


在使用下列任何請求資料之前，請先進行以下替換：

- <var translate="no">PROJECT_NUMBER</var>：您的 Google Cloud 專案編號。例如，`my-project`。
- <var translate="no">LOCATION</var>：監控工作的位置。例如，`us-central1`。
- <var translate="no">MONITORING_JOB_ID</var>：監控工作的 ID。例如，`0987654321`。

若要傳送您的請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI；或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/modelDeploymentMonitoringJobs/MONITORING_JOB_ID"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/modelDeploymentMonitoringJobs/MONITORING_JOB_ID" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/MONITORING_JOB_ID",
  ...
  "done": true,
  ...
}
```

<br />

## 分析偏斜與漂移資料

您可以使用 Google Cloud console 來視覺化每個受監控特徵的分佈，並瞭解哪些變化導致了偏斜或漂移。您可以將特徵值分佈查看為直方圖。

### Console

1. 若要在 Google Cloud console 中前往特徵分佈直方圖，請前往**端點**頁面。

   [前往端點](https://console.cloud.google.com/agent-platform/endpoints/)
2. 在**端點**頁面中，按一下要分析的端點。

3. 在您選取的端點詳細資料頁面上，會列出部署在該端點上的所有模型。按一下要分析的模型名稱。

4. 模型的詳細資料頁面會列出模型的輸入特徵，以及相關資訊，例如每個特徵的警示閾值和該特徵先前的警示次數。

5. 若要分析特徵，請按一下特徵名稱。頁面會顯示該特徵的特徵分佈直方圖。

   對於每個受監控的特徵，您可以在 Google Cloud console 中查看最近 50 個監控工作的分佈。對於偏斜偵測，訓練資料分佈會顯示在輸入資料分佈旁邊：

   ![顯示偏斜偵測的輸入資料分佈與訓練資料分佈範例的直方圖。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-monitoring/images/skew_detection_distribution.png)

   將資料分佈視覺化為直方圖，可讓您快速聚焦於資料中發生的變化。之後，您可能會決定調整特徵產生管線或重新訓練模型。

## 後續步驟

- 遵循 [API 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs.md.txt)，使用模型監控。
- 遵循 [gcloud CLI 文件](https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-monitoring-jobs.md.txt)，使用模型監控。
- 在 Colab 中試用範例筆記本[（在 Colab 中開啟）](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)，或[在 GitHub 上查看](https://www.github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)。
- 瞭解模型監控如何[計算訓練-推論偏斜與預測漂移](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview)。
