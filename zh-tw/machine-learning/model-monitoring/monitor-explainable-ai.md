---
title: "監控 Explainable AI"
original_title: "Monitor Explainable AI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/monitor-explainable-ai"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何搭配 [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai) 使用 Gemini Enterprise Agent Platform Model Monitoring，以偵測類別型與數值型輸入特徵的特徵歸因偏斜與漂移。

## 以特徵歸因為基礎的監控總覽

「特徵歸因」表示模型中每個特徵對每個給定執行個體的預測貢獻了多少。當您請求預測時，會依模型取得相應的預測值。當您請求「說明」時，則會取得預測結果以及特徵歸因資訊。

歸因分數與特徵對模型預測的貢獻成正比。歸因分數通常帶有正負號，表示某個特徵有助於將預測推高或推低。所有特徵的歸因加總必須等於模型的預測分數。

透過監控特徵歸因，Model Monitoring 會追蹤某個特徵對模型預測的貢獻隨時間的變化。關鍵特徵的歸因分數發生變化，往往表示該特徵已發生改變，可能影響模型預測的準確度。

如需瞭解特徵歸因分數的計算方式，請參閱[特徵歸因方法](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview#feature-attribution-methods)。

### 特徵歸因訓練—服務偏斜與預測漂移

當您為已啟用 Vertex Explainable AI 的模型建立監控工作時，Model Monitoring 會同時監控特徵分佈與特徵歸因的偏斜或漂移。如需瞭解特徵分佈的偏斜與漂移，請參閱 [Gemini Enterprise Agent Platform Model Monitoring 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview)。

對於特徵歸因：

- 「訓練—服務偏斜」是指某個特徵在實際運作環境中的歸因分數，偏離該特徵在原始訓練資料中的歸因分數。

- 「預測漂移」是指某個特徵在實際運作環境中的歸因分數隨時間發生顯著變化。

如果您提供模型的原始訓練資料集，就可以啟用偏斜偵測；否則，您應啟用漂移偵測。您也可以同時啟用偏斜與漂移偵測。

## 必要條件

若要將 Model Monitoring 搭配 Vertex Explainable AI 使用，請完成下列事項：

1. 如果您要啟用偏斜偵測，請將訓練資料或訓練資料集的[批次說明工作](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/getting-explanations.md.txt#batch)輸出上傳至 [Cloud Storage](https://docs.cloud.google.com/storage/docs/uploading-objects.md.txt) 或 [BigQuery](https://docs.cloud.google.com/bigquery/docs/loading-data.md.txt)，並取得該資料的 URI 連結。對於漂移偵測，不需要訓練資料或說明基準。

2. 在 Agent Platform 中備妥一個模型，其類型為[表格型 AutoML](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview)或匯入的表格型[自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)：

   - 表格型 AutoML 模型已自動設定 Vertex Explainable AI，因此您可以直接跳至[啟用偏斜或漂移偵測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/monitor-explainable-ai.md.txt#create-model-monitoring-job)。請注意，僅支援分類與迴歸模型。

   - 匯入的自訂訓練模型必須在建立、匯入或部署模型時[設定為使用 Vertex Explainable AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/monitor-explainable-ai#enable-feature-attribution-skew-or-drift-detection)。

3. 在建立、匯入或部署模型時，[設定模型](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations)以使用 Vertex Explainable AI。模型的 [`ExplanationSpec.ExplanationParameters`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ExplanationSpec.md.txt#explanationparameters) 欄位必須已填寫。

4. 選用：對於自訂訓練模型，請將模型的[分析執行個體結構描述](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/schemas)上傳至 Cloud Storage。Model Monitoring 需要結構描述才能開始監控程序並計算偏斜偵測的基準分佈。如果您在建立工作時未提供結構描述，工作會維持在待處理狀態，直到 Model Monitoring 能夠從模型收到的前 1000 個預測請求中自動剖析結構描述為止。

## 啟用偏斜或漂移偵測

若要設定偏斜偵測或漂移偵測，請建立模型部署監控工作：

### Console

若要使用 Google Cloud console 建立模型部署監控工作，請建立端點：

> [!NOTE]
> **注意：** 若要為現有端點啟用模型監控，請[編輯端點的設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring#update-model-monitoring-job)。

1. 在 Google Cloud console 中，前往「Agent Platform Endpoints」頁面。

   [前往 Endpoints](https://console.cloud.google.com/agent-platform/endpoints/)
2. 點按「Create Endpoint」。

3. 在「New endpoint」窗格中，為端點命名並設定區域。

4. 點按「Continue」。

5. 在「Model name」欄位中，選取匯入的自訂訓練模型或表格型 AutoML 模型。

6. 在「Version」欄位中，為模型選取版本。

7. 點按「Continue」。

8. 在「Model monitoring」窗格中，確認「Enable model monitoring for this endpoint」已切換為開啟。您設定的任何監控設定都會套用至部署到該端點的所有模型。

9. 輸入「Monitoring job display name」。

10. 輸入「Monitoring window length」。

11. 在「Notification emails」欄位中，輸入一或多個以半形逗號分隔的電子郵件地址，以便在模型超過快訊閾值時接收快訊。

12. （選用）在「Notification channels」欄位中，選取 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/support/notification-options.md.txt) 管道，以便在模型超過快訊閾值時接收快訊。您可以選取現有的 Cloud Monitoring 管道，或點按「Manage notification channels」建立新的管道。Console 支援 PagerDuty、Slack 與 Pub/Sub 通知管道。

13. 輸入「Sampling rate」。

14. 選用：輸入「Prediction input schema」與「Analysis input schema」。

15. 點按「Continue」。「Monitoring objective」窗格隨即開啟，並提供偏斜或漂移偵測選項：

    ### 偏斜偵測

    1. 選取「Training-serving skew detection」。
    2. 在「Training data source」下方，提供訓練資料來源。
    3. 在「Target column」下方，輸入訓練資料中模型要預測的資料欄名稱。這個欄位會排除在監控分析之外。
    4. 選用：在「Alert thresholds」下方，指定觸發快訊的閾值。如需瞭解閾值格式，請將指標停留在 Help 圖示上。
    5. 點按「Create」。

    ### 漂移偵測

    1. 選取「Prediction drift detection」。
    2. 選用：在「Alert thresholds」下方，指定觸發快訊的閾值。如需瞭解閾值格式，請將指標停留在 Help 圖示上。
    3. 點按「Create」。

### gcloud

若要使用 gcloud CLI 建立模型部署監控工作，請先[將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt#aiplatform_create_endpoint_sample-gcloud)。

監控工作設定會套用至端點下所有已部署的模型。

執行 [`gcloud ai model-monitoring-jobs create`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-monitoring-jobs/create.md.txt) 指令：

```
gcloud ai model-monitoring-jobs create \
  --project=PROJECT_ID \
  --region=REGION \
  --display-name=MONITORING_JOB_NAME \
  --emails=EMAIL_ADDRESS_1,EMAIL_ADDRESS_2 \
  --endpoint=ENDPOINT_ID \
  --feature-thresholds=FEATURE_1=THRESHOLD_1,FEATURE_2=THRESHOLD_2 \
  --prediction-sampling-rate=SAMPLING_RATE \
  --monitoring-frequency=MONITORING_FREQUENCY \
  --target-field=TARGET_FIELD \
  --bigquery-uri=BIGQUERY_URI
```

其中：

- <var translate="no">PROJECT_ID</var> 是您的 Google Cloud 專案 ID。例如 `my-project`。

- <var translate="no">REGION</var> 是監控工作的所在位置。例如 `us-central1`。

- <var translate="no">MONITORING_JOB_NAME</var> 是監控工作的名稱。例如 `my-job`。

- <var translate="no">EMAIL_ADDRESS</var> 是您希望接收 Model Monitoring 快訊的電子郵件地址。例如 `example@example.com`。

- <var translate="no">ENDPOINT_ID</var> 是部署模型的端點 ID。例如 `1234567890987654321`。

- 選用：<var translate="no">FEATURE_1=THRESHOLD_1</var> 是您要監控的每個特徵的快訊閾值。例如，若您指定 `Age=0.4`，當輸入分佈與基準分佈之間的 \[statistical distance\]\[stat-distance\] 對於 `Age` 特徵超過 0.4 時，Model Monitoring 就會記錄快訊。

- 選用：<var translate="no">SAMPLING_RATE</var> 是您希望記錄的傳入預測請求比例。例如 `0.5`。如果未指定，Model Monitoring 會記錄所有預測請求。

- 選用：<var translate="no">MONITORING_FREQUENCY</var> 是您希望監控工作針對最近記錄的輸入執行的頻率。最小粒度為 1 小時，預設值為 24 小時。例如 `2`。

- （僅偏斜偵測需要）<var translate="no">TARGET_FIELD</var> 是模型要預測的欄位。這個欄位會排除在監控分析之外。例如 `housing-price`。

- （僅偏斜偵測需要）<var translate="no">BIGQUERY_URI</var> 是儲存在 BigQuery 中的訓練資料集連結，格式如下：

  ```
  bq://\PROJECT.\DATASET.\TABLE
  ```

  例如 `bq://\my-project.\housing-data.\san-francisco`。

  您可以將 `bigquery-uri` 旗標替換為訓練資料集的其他連結：
  - 對於儲存在 Cloud Storage 值區中的 CSV 檔案，請使用 `--data-format=csv --gcs-uris=gs://BUCKET_NAME/OBJECT_NAME`。

  - 對於儲存在 Cloud Storage 值區中的 TFRecord 檔案，請使用 `--data-format=tf-record --gcs-uris=gs://BUCKET_NAME/OBJECT_NAME`。

  - 對於\[表格型 AutoML 受管資料集\]\[dataset-id\]，請使用 `--dataset=DATASET_ID`。

### Python SDK

如需瞭解完整的端對端 Model Monitoring API 工作流程，請參閱[範例筆記本](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)。

### REST API

1. 如果尚未完成，請先[將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt#aiplatform_create_endpoint_sample-gcloud)。

2. 透過[取得端點資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api#retrieve_the_endpoint_id)擷取模型的已部署模型 ID。請記下 <var translate="no">DEPLOYED_MODEL_ID</var>，也就是回應中的 `deployedModels.id` 值。

3. 建立模型監控工作請求。下列操作說明示範如何為含有歸因的漂移偵測建立基本監控工作。對於偏斜偵測，請將 [`explanationBaseline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs.md.txt#explanationconfig) 物件加入請求 JSON 主體中的 `explanationConfig` 欄位，並提供下列其中一項：

   - 訓練資料集的[批次說明工作](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/getting-explanations.md.txt#batch)輸出。

   - [`TrainingDataset`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs.md.txt#trainingdataset)，服務會對其執行 `BatchExplain` 工作以產生基準。

   如需詳細資訊，請參閱[監控工作參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs.md.txt)。


   使用任何請求資料之前，請先進行下列替換：
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。例如 `my-project`。
   - <var translate="no">LOCATION</var>：監控工作的所在位置。例如 `us-central1`。
   - <var translate="no">MONITORING_JOB_NAME</var>：監控工作的名稱。例如 `my-job`。
   - <var translate="no">PROJECT_NUMBER</var>：您的 Google Cloud 專案編號。例如 `1234567890`。
   - <var translate="no">ENDPOINT_ID</var> 是模型所部署端點的 ID。例如 `1234567890`。
   - <var translate="no">DEPLOYED_MODEL_ID</var>：已部署模型的 ID。
   - <var translate="no">FEATURE</var>:<var scope="VALUE" translate="no">VALUE</var> 是您要監控的每個特徵的快訊閾值。例如 `"housing-latitude": {"value": 0.4}`。當輸入特徵分佈與其對應基準之間的[統計距離](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt#stat-distance)超過指定閾值時，系統就會記錄快訊。根據預設，系統會監控每個類別型與數值型特徵，閾值為 0.3。
   - <var translate="no">EMAIL_ADDRESS</var>：您希望接收 Model Monitoring 快訊的電子郵件地址。例如 `example@example.com`。
   - <var translate="no">NOTIFICATION_CHANNELS</var>：[Cloud Monitoring 通知管道](https://docs.cloud.google.com/monitoring/support/notification-options.md.txt)清單，您希望在這些管道接收 Model Monitoring 快訊。請使用通知管道的資源名稱，您可以透過[列出專案中的通知管道](https://docs.cloud.google.com/monitoring/alerts/using-channels-api#api-list-channels)取得這些名稱。例如 `"projects/my-project/notificationChannels/1355376463305411567",
     "projects/my-project/notificationChannels/1355376463305411568"`。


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
           "explanationConfig": {
               "enableFeatureAttributes": true
           }
         }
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
     }
   }
   ```

   若要傳送請求，請展開下列其中一個選項：

   #### curl (Linux, macOS, or Cloud Shell)

   > [!NOTE]
   > **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI），以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，即可在目前目錄中建立或覆寫這個檔案：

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
           "explanationConfig": {
               "enableFeatureAttributes": true
           }
         }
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
     }
   }
   EOF
   ```


   然後執行下列指令來傳送 REST 請求：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/modelDeploymentMonitoringJobs"
   ```

   #### PowerShell (Windows)

   > [!NOTE]
   > **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，即可在目前目錄中建立或覆寫這個檔案：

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
           "explanationConfig": {
               "enableFeatureAttributes": true
           }
         }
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
     }
   }
   '@  | Out-File -FilePath request.json -Encoding utf8
   ```


   然後執行下列指令來傳送 REST 請求：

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

建立監控工作後，Model Monitoring 會將傳入的預測請求記錄在產生的 BigQuery 資料表中，資料表名稱為 `PROJECT_ID.model_deployment_monitoring_ENDPOINT_ID.serving_predict`。如果已啟用[請求—回應記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging.md.txt#model-monitoring)，Model Monitoring 會將傳入的請求記錄在請求—回應記錄所使用的同一個 BigQuery 資料表中。

請參閱[使用 Model Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring.md.txt)，瞭解如何執行下列選用工作：

- 更新 Model Monitoring 工作。

- 為 Model Monitoring 工作設定快訊。

- 為異常設定快訊。

## 分析特徵歸因偏斜與漂移資料

您可以使用 Google Cloud console 將每個受監控特徵的特徵歸因視覺化，並瞭解哪些變化導致了偏斜或漂移。如需瞭解如何分析特徵分佈資料，請參閱[分析偏斜與漂移資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring#analyzing-skew-drift)。

![計分卡範例，顯示偏斜偵測的預測資料特徵歸因與訓練資料特徵歸因。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-monitoring/images/attribution_trend.png)

在穩定的機器學習系統中，特徵的相對重要性一般會隨時間維持相對穩定。如果重要特徵的重要性下降，可能表示該特徵發生了某些變化。特徵重要性漂移或偏斜的常見原因包括下列各項：

- 資料來源變更。
- 資料結構描述與記錄變更。
- 終端使用者組合或行為變更（例如因季節變化或異常事件所致）。
- 由另一個機器學習模型產生的特徵發生上游變更。以下是一些範例：
  - 模型更新導致涵蓋範圍增加或減少（整體或個別分類值）。
  - 模型效能變更（會改變特徵的意義）。
  - 資料管線更新，可能導致整體涵蓋範圍減少。

此外，分析特徵歸因偏斜與漂移資料時，請考量下列事項：

- **追蹤最重要的特徵。** 特徵歸因的大幅變化，表示該特徵對預測的貢獻已改變。由於預測分數等於特徵貢獻的總和，最重要特徵的大幅歸因漂移通常表示模型預測出現大幅漂移。

- **監控所有特徵表示法。** 特徵歸因一律為數值，無論基礎特徵類型為何。由於歸因具有可加性，多維特徵（例如嵌入）的歸因可以透過加總各維度的歸因，化約為單一數值。這樣一來，您就能對所有特徵類型使用標準的單變量漂移偵測方法。

- **考量特徵交互作用。** 某個特徵的歸因會考量該特徵對預測的貢獻，包括其個別貢獻以及與其他特徵交互作用的貢獻。如果某個特徵與其他特徵的交互作用改變，即使該特徵的邊際分佈維持不變，歸因於該特徵的分佈也會改變。

- **監控特徵群組。** 由於歸因具有可加性，您可以將相關特徵的歸因加總，以取得特徵群組的歸因。例如，在信用貸款模型中，將所有與貸款類型相關的特徵（例如 "grade"、"sub_grade"、"purpose"）的歸因合併，即可取得單一貸款歸因。接著便可追蹤這個群組層級歸因，以監控特徵群組的變化。

## 接下來

- 遵循 [API 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs.md.txt)使用 Model Monitoring。
- 遵循 [gcloud CLI 文件](https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-monitoring-jobs.md.txt)使用 Model Monitoring。
- 在 [Colab 中試用範例筆記本](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)，或[在 GitHub 上查看](https://www.github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)。
- 瞭解 Model Monitoring 如何[計算訓練—服務偏斜與預測漂移](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview)。
