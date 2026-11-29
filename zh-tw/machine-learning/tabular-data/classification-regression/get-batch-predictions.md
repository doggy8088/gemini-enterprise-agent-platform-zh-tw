---
title: "取得批次推論"
original_title: "Get batch predictions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁說明如何使用 Google Cloud 控制台或 Agent Platform API，向已訓練好的 AutoML 分類或迴歸模型提出批次推論請求。

批次推論請求是非同步請求（相對於[線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-online-predictions.md.txt)，後者是同步請求）。您可以直接向模型資源請求批次推論，不必將模型部署至端點。對於表格資料，當您不需要立即回應，並想透過單一請求處理累積的資料時，請使用批次推論。

如要提出批次推論請求，請指定輸入來源與輸出格式，Gemini Enterprise Agent Platform 會將推論結果儲存在該輸出位置。

> [!NOTE]
> **注意：**使用 Google Cloud 控制台建立批次推論時，為了盡量縮短處理時間，請選取與模型位於相同區域的輸入與輸出位置。如果您使用 API 建立批次推論，請將請求傳送至與輸入及輸出位置位於相同區域，或在地理位置上相近的服務端點（例如 `https://us-central1-aiplatform.googleapis.com`）。

## 開始之前

在提出批次推論請求之前，您必須先[訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model.md.txt)一個 AutoML 模型。

## 輸入資料

批次推論請求的輸入資料是模型用來進行推論的資料。對於分類或迴歸模型，您可以透過下列其中一種格式提供輸入資料：

- BigQuery 資料表
- Cloud Storage 中的 CSV 物件

建議您為輸入資料使用與訓練模型時相同的格式。例如，如果您使用 BigQuery 中的資料訓練模型，最好使用 BigQuery 資料表做為批次推論的輸入。由於 Gemini Enterprise Agent Platform 會將所有 CSV 輸入欄位視為字串，混合訓練與輸入資料格式可能會導致錯誤。

您的資料來源必須包含表格資料，且包含訓練模型時使用的所有資料欄（順序不限）。您可以納入訓練資料中沒有的資料欄，或訓練資料中有但未用於訓練的資料欄。這些額外的資料欄會包含在輸出中，但不會影響推論結果。

### 輸入資料需求

### BigQuery 資料表

如果您選擇 BigQuery 資料表做為輸入，必須確保符合下列事項：

- BigQuery 資料來源資料表不得大於 100 GB。
- 如果資料表位於其他專案中，您必須在該專案中將 `BigQuery Data Editor` 角色授予 Agent Platform 服務帳戶。

### CSV 檔案

如果您選擇 Cloud Storage 中的 CSV 物件做為輸入，必須確保符合下列事項：

- 資料來源必須以含有資料欄名稱的標頭列開頭。
- 每個資料來源物件不得大於 10 GB。您可以納入多個檔案，總量上限為 100 GB。
- 如果 Cloud Storage 值區位於其他專案中，您必須在該專案中將 `Storage Object Creator` 角色授予 Agent Platform 服務帳戶。
- 您必須將所有字串以雙引號 (") 括起來。

## 輸出格式

批次推論請求的輸出格式不必與輸入格式相同。例如，如果您使用 BigQuery 資料表做為輸入，可以將結果輸出至 Cloud Storage 中的 CSV 物件。

## 向模型提出批次推論請求

如要向 AutoML 模型提出批次推論請求，您可以使用 Google Cloud 控制台或 Agent Platform API。輸入資料來源可以是儲存在 Cloud Storage 值區中的 CSV 物件，或是 BigQuery 資料表。視您提交的輸入資料量而定，批次推論工作可能需要一些時間才能完成。

### Google Cloud 控制台

使用 Google Cloud 控制台請求批次推論。

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往「批次推論」頁面。

   [前往「批次推論」](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 按一下「建立」，開啟「新增批次推論」視窗。
3. 在「定義批次推論」 ，完成下列步驟：
   1. 輸入批次推論的名稱。
   2. 在「模型名稱」中，選取要用於此次批次推論的模型名稱。
   3. 在「版本」中，選取要用於此次批次推論的模型版本。
   4. 在「選取來源」 ，選取來源輸入資料是 Cloud Storage 上的 CSV 檔案，還是 BigQuery 中的資料表。
      - 對於 CSV 檔案，請指定 CSV 輸入檔案所在的 Cloud Storage 位置。
      - 對於 BigQuery 資料表，請指定資料表所在的專案 ID、BigQuery 資料集 ID，以及 BigQuery 資料表或檢視表 ID。
   5. 在「輸出」 ，選取「CSV」或「BigQuery」 。
      - 對於 CSV，請指定 Gemini Enterprise Agent Platform 儲存輸出的 Cloud Storage 值區。
      - 對於 BigQuery，您可以指定專案 ID 或現有的資料集：
        - 如要指定專案 ID，請在「Google Cloud 專案 ID」欄位中輸入專案 ID。Gemini Enterprise Agent Platform 會為您建立新的輸出資料集。
        - 如要指定現有的資料集，請在「Google Cloud 專案 ID」欄位中輸入其 BigQuery 路徑，例如 `bq://projectid.datasetid`。
      - **選用**。您可以請求附帶解釋的推論（也稱為特徵歸因），瞭解模型如何得出推論。局部特徵重要性值會告訴您每個特徵對推論結果的貢獻程度。特徵歸因會透過 [Vertex Explainable AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations.md.txt) 納入 Agent Platform 推論。


        如要啟用特徵歸因，請選取「啟用此模型的特徵歸因」。只有在輸出目的地為 BigQuery 或 Cloud Storage 上的 JSONL 時，才能使用這個選項。Cloud Storage 上的 CSV 不支援特徵歸因。
4. 選用：批次推論的 [**模型監控**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt)分析已推出 [Preview](https://cloud.google.com/products/#product-launch-stages) 版。請參閱[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/model-monitoring-batch-predictions.md.txt#prerequisites)，瞭解如何為批次推論工作新增偏差偵測設定。
   1. 按一下以開啟「啟用此批次推論的模型監控」。
   2. 選取「訓練資料來源」。輸入所選訓練資料來源的資料路徑或位置。
   3. 選用：在「提醒閾值」下方，指定觸發提醒的閾值。
   4. 在「通知電子郵件」中，輸入一或多個以逗號分隔的電子郵件地址，以便在模型超出提醒閾值時接收提醒。
   5. 選用：在「通知管道」 ，新增 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/support/notification-options.md.txt) 管道，以便在模型超出提醒閾值時接收提醒。您可以選取現有的 Cloud Monitoring 管道，或按一下「管理通知管道」建立新的管道。控制台支援 PagerDuty、Slack 和 Pub/Sub 通知管道。
5. 按一下「建立」。

### API：BigQuery

### REST


您可以使用
[batchPredictionJobs.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs/create.md.txt)
方法來請求批次推論。


在使用任何請求資料之前，請進行下列替換：

- <var translate="no">LOCATION_ID</var>：儲存模型並執行批次推論工作的區域。例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var translate="no">BATCH_JOB_NAME</var>：批次工作的顯示名稱
- <var translate="no">MODEL_ID</var>：要用於進行推論的模型 ID
- <var translate="no">INPUT_URI</var>：BigQuery 資料來源的參照。格式如下：

  ```
  bq://bqprojectId.bqDatasetId.bqTableId
  ```
- <var translate="no">OUTPUT_URI</var>：BigQuery 目的地（推論寫入的位置）的參照。請指定專案 ID，並可**選擇**指定現有的資料集 ID。如果您只指定專案 ID，Agent Platform 會為您建立新的輸出資料集。請使用下列格式：

  ```
  bq://bqprojectId.bqDatasetId
  ```
- <var translate="no">MACHINE_TYPE</var>：要用於此次批次推論工作的機器資源。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。
- <var translate="no">STARTING_REPLICA_COUNT</var>：此次批次推論工作的起始節點數量。節點數量可視負載需求增加或減少，最高不超過節點數量上限，但絕不會低於這個數量。
- <var translate="no">MAX_REPLICA_COUNT</var>：此次批次推論工作的節點數量上限。節點數量可視負載需求增加或減少，但絕不會超過上限。選用，預設值為 10。
- <var translate="no">GENERATE_EXPLANATION</var>：您可以請求附帶解釋的推論（也稱為特徵歸因），瞭解模型如何得出推論。局部特徵重要性值會告訴您每個特徵對推論結果的貢獻程度。特徵歸因會透過 [Vertex Explainable AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations.md.txt) 納入 Agent Platform 推論。


  預設值為 *false*。請設為 *true* 以啟用特徵歸因。


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs
```


請求 JSON 主體：

```
{
  "displayName": "BATCH_JOB_NAME",
  "model": "MODEL_ID",
  "inputConfig": {
    "instancesFormat": "bigquery",
    "bigquerySource": {
      "inputUri": "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat": "bigquery",
    "bigqueryDestination": {
      "outputUri": "OUTPUT_URI"
    }
  },
  "dedicatedResources": {
    "machineSpec": {
      "machineType": "MACHINE_TYPE",
      "acceleratorCount": "0"
    },
    "startingReplicaCount": STARTING_REPLICA_COUNT,
    "maxReplicaCount": MAX_REPLICA_COUNT
  },

  "generateExplanation": GENERATE_EXPLANATION

}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI），以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs/67890",
  "displayName": "batch_job_1 202005291958",
  "model": "projects/12345/locations/us-central1/models/5678",
  "state": "JOB_STATE_PENDING",
  "inputConfig": {
    "instancesFormat": "bigquery",
    "bigquerySource": {
      "inputUri": "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat": "bigquery",
    "bigqueryDestination": {
        "outputUri": bq://12345
    }
  },
  "dedicatedResources": {
    "machineSpec": {
      "machineType": "n1-standard-32",
      "acceleratorCount": "0"
    },
    "startingReplicaCount": 2,
    "maxReplicaCount": 6
  },
  "manualBatchTuningParameters": {
    "batchSize": 4
  },
  "generateExplanation": false,
  "outputInfo": {
    "bigqueryOutputDataset": "bq://12345.reg_model_2020_10_02_06_04
  }
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-09-30T02:58:44.341643Z",
  "updateTime": "2020-09-30T02:58:44.341643Z",
}
```

### Java


在試用此範例之前，請先按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定操作說明進行設定。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

在下列範例中，請將 <var translate="no">INSTANCES_FORMAT</var> 和 <var translate="no">PREDICTIONS_FORMAT</var> 替換為 \`bigquery\`。如要瞭解如何替換其他預留位置，請參閱本節的 \`REST \& CMD LINE\` 分頁。

```java
import com.google.cloud.aiplatform.v1.BatchPredictionJob;
import com.google.cloud.aiplatform.v1.BigQueryDestination;
import com.google.cloud.aiplatform.v1.BigQuerySource;
import com.google.cloud.aiplatform.v1.JobServiceClient;
import com.google.cloud.aiplatform.v1.JobServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.ModelName;
import com.google.gson.JsonObject;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;

public class CreateBatchPredictionJobBigquerySample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String displayName = "DISPLAY_NAME";
    String modelName = "MODEL_NAME";
    String instancesFormat = "INSTANCES_FORMAT";
    String bigquerySourceInputUri = "BIGQUERY_SOURCE_INPUT_URI";
    String predictionsFormat = "PREDICTIONS_FORMAT";
    String bigqueryDestinationOutputUri = "BIGQUERY_DESTINATION_OUTPUT_URI";
    createBatchPredictionJobBigquerySample(
        project,
        displayName,
        modelName,
        instancesFormat,
        bigquerySourceInputUri,
        predictionsFormat,
        bigqueryDestinationOutputUri);
  }

  static void createBatchPredictionJobBigquerySample(
      String project,
      String displayName,
      String model,
      String instancesFormat,
      String bigquerySourceInputUri,
      String predictionsFormat,
      String bigqueryDestinationOutputUri)
      throws IOException {
    JobServiceSettings settings =
        JobServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (JobServiceClient client = JobServiceClient.create(settings)) {
      JsonObject jsonModelParameters = new JsonObject();
      Value.Builder modelParametersBuilder = Value.newBuilder();
      JsonFormat.parser().merge(jsonModelParameters.toString(), modelParametersBuilder);
      Value modelParameters = modelParametersBuilder.build();
      BigQuerySource bigquerySource =
          BigQuerySource.newBuilder().setInputUri(bigquerySourceInputUri).build();
      BatchPredictionJob.InputConfig inputConfig =
          BatchPredictionJob.InputConfig.newBuilder()
              .setInstancesFormat(instancesFormat)
              .setBigquerySource(bigquerySource)
              .build();
      BigQueryDestination bigqueryDestination =
          BigQueryDestination.newBuilder().setOutputUri(bigqueryDestinationOutputUri).build();
      BatchPredictionJob.OutputConfig outputConfig =
          BatchPredictionJob.OutputConfig.newBuilder()
              .setPredictionsFormat(predictionsFormat)
              .setBigqueryDestination(bigqueryDestination)
              .build();
      String modelName = ModelName.of(project, location, model).toString();
      BatchPredictionJob batchPredictionJob =
          BatchPredictionJob.newBuilder()
              .setDisplayName(displayName)
              .setModel(modelName)
              .setModelParameters(modelParameters)
              .setInputConfig(inputConfig)
              .setOutputConfig(outputConfig)
              .build();
      LocationName parent = LocationName.of(project, location);
      BatchPredictionJob response = client.createBatchPredictionJob(parent, batchPredictionJob);
      System.out.format("response: %s\n", response);
      System.out.format("\tName: %s\n", response.getName());
    }
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱[安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

在下列範例中，請將 \`instances_format\` 和 \`predictions_format\` 參數設為 \`"bigquery"\`。如要瞭解如何設定其他參數，請參閱本節的 \`REST \& CMD LINE\` 分頁。

    from google.cloud import aiplatform_v1beta1
    from google.protobuf import json_format
    from google.protobuf.struct_pb2 import Value


    def create_batch_prediction_job_bigquery_sample(
        project: str,
        display_name: str,
        model_name: str,
        instances_format: str,
        bigquery_source_input_uri: str,
        predictions_format: str,
        bigquery_destination_output_uri: str,
        location: str = "us-central1",
        api_endpoint: str = "us-central1-aiplatform.googleapis.com",
    ):
        # The AI Platform services require regional API endpoints.
        client_options = {"api_endpoint": api_endpoint}
        # Initialize client that will be used to create and send requests.
        # This client only needs to be created once, and can be reused for multiple requests.
        client = aiplatform_v1beta1.JobServiceClient(client_options=client_options)
        model_parameters_dict = {}
        model_parameters = json_format.ParseDict(model_parameters_dict, Value())

        batch_prediction_job = {
            "display_name": display_name,
            # Format: 'projects/{project}/locations/{location}/models/{model_id}'
            "model": model_name,
            "model_parameters": model_parameters,
            "input_config": {
                "instances_format": instances_format,
                "bigquery_source": {"input_uri": bigquery_source_input_uri},
            },
            "output_config": {
                "predictions_format": predictions_format,
                "bigquery_destination": {"output_uri": bigquery_destination_output_uri},
            },
            # optional
            "generate_explanation": True,
        }
        parent = f"projects/{project}/locations/{location}"
        response = client.create_batch_prediction_job(
            parent=parent, batch_prediction_job=batch_prediction_job
        )
        print("response:", response)

### API：Cloud Storage

### REST


您可以使用
[batchPredictionJobs.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs/create.md.txt)
方法來請求批次推論。


在使用任何請求資料之前，請進行下列替換：

- <var translate="no">LOCATION_ID</var>：儲存模型並執行批次推論工作的區域。例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：
- <var translate="no">BATCH_JOB_NAME</var>：批次工作的顯示名稱
- <var translate="no">MODEL_ID</var>：要用於進行推論的模型 ID
- <var translate="no">URI</var>：Cloud Storage 值區的路徑（URI），其中包含訓練資料。可以有多個路徑。每個 URI 的格式如下：

  ```
  gs://bucketName/pathToFileName
  ```
- <var translate="no">OUTPUT_URI_PREFIX</var>：推論寫入的 Cloud Storage 目的地路徑。Agent Platform 會將批次推論寫入此路徑下以時間戳記命名的子目錄中。請將此值設為格式如下的字串：

  ```
  gs://bucketName/pathToOutputDirectory
  ```
- <var translate="no">MACHINE_TYPE</var>：要用於此次批次推論工作的機器資源。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。
- <var translate="no">STARTING_REPLICA_COUNT</var>：此次批次推論工作的起始節點數量。節點數量可視負載需求增加或減少，最高不超過節點數量上限，但絕不會低於這個數量。
- <var translate="no">MAX_REPLICA_COUNT</var>：此次批次推論工作的節點數量上限。節點數量可視負載需求增加或減少，但絕不會超過上限。選用，預設值為 10。
- <var translate="no">GENERATE_EXPLANATION</var>：您可以請求附帶解釋的推論（也稱為特徵歸因），瞭解模型如何得出推論。局部特徵重要性值會告訴您每個特徵對推論結果的貢獻程度。特徵歸因會透過 [Vertex Explainable AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations.md.txt) 納入 Agent Platform 推論。


  預設值為 *false*。請設為 *true* 以啟用特徵歸因。只有在輸出目的地為 JSONL 時，才能使用這個選項。Cloud Storage 上的 CSV 不支援特徵歸因。


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs
```


請求 JSON 主體：

```
{
  "displayName": "BATCH_JOB_NAME",
  "model": "MODEL_ID",
  "inputConfig": {
    "instancesFormat": "csv",
    "gcsSource": {
      "uris": [
        URI1,...
      ]
    },
  },
  "outputConfig": {
    "predictionsFormat": "csv",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_URI_PREFIX"
    }
  },
  "dedicatedResources": {
    "machineSpec": {
      "machineType": "MACHINE_TYPE",
      "acceleratorCount": "0"
    },
    "startingReplicaCount": STARTING_REPLICA_COUNT,
    "maxReplicaCount": MAX_REPLICA_COUNT
  },

  "generateExplanation": GENERATE_EXPLANATION

}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI），以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT__ID/locations/LOCATION_ID/batchPredictionJobs/67890",
  "displayName": "batch_job_1 202005291958",
  "model": "projects/12345/locations/us-central1/models/5678",
  "state": "JOB_STATE_PENDING",
  "inputConfig": {
    "instancesFormat": "csv",
    "gcsSource": {
      "uris": [
        "gs://bp_bucket/reg_mode_test"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "csv",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_URI_PREFIX"
    }
  },
  "dedicatedResources": {
    "machineSpec": {
      "machineType": "n1-standard-32",
      "acceleratorCount": "0"
    },
    "startingReplicaCount": 2,
    "maxReplicaCount": 6
  },
  "manualBatchTuningParameters": {
    "batchSize": 4
  }
  "outputInfo": {
    "gcsOutputDataset": "OUTPUT_URI_PREFIX/prediction-batch_job_1 202005291958-2020-09-30T02:58:44.341643Z"
  }
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-09-30T02:58:44.341643Z",
  "updateTime": "2020-09-30T02:58:44.341643Z",
}
```

## 擷取批次推論結果

Gemini Enterprise Agent Platform 會將批次推論的輸出傳送至您指定的目的地，可能是 BigQuery 或 Cloud Storage。

### BigQuery

*輸出資料集*

如果您使用 BigQuery，批次推論的輸出會儲存在輸出資料集中。如果您先前已向 Gemini Enterprise Agent Platform 提供資料集，資料集的名稱（<var translate="no">BQ_DATASET_NAME</var>）就是您先前提供的名稱。如果您沒有提供輸出資料集，Gemini Enterprise Agent Platform 會為您建立一個。您可以透過下列步驟找到其名稱（<var translate="no">BQ_DATASET_NAME</var>）：

1. 在 Google Cloud 控制台中，前往 Gemini Enterprise Agent Platform「批次推論」頁面。

   [前往「批次推論」](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 選取您建立的推論。
3. 輸出資料集會顯示在「匯出位置」 。資料集名稱的格式如下：`prediction_MODEL_NAME_TIMESTAMP`

*輸出資料表*


輸出資料集包含下列三個輸出資料表中的一或多個：

- 推論資料表


  此資料表針對輸入資料中請求推論的每一列各有一列（亦即 <var translate="no">TARGET_COLUMN_NAME</var> = null 的資料列）。
- 錯誤資料表


  此資料表針對批次推論期間遇到的每個非重大錯誤各有一列。每個非重大錯誤對應輸入資料中 Agent Platform 無法為其傳回預測的一列。

*推論資料表*


資料表的名稱（<var translate="no">BQ_PREDICTIONS_TABLE_NAME</var>）是在 `predictions_` 後面加上批次推論工作開始的時間戳記所組成：`predictions_TIMESTAMP`

如要擷取推論，請前往 BigQuery 頁面。

[前往 BigQuery](https://console.cloud.google.com/bigquery)
查詢的格式取決於您的模型類型：

**分類：**

```sql
SELECT predicted_TARGET_COLUMN_NAME.classes AS classes,
predicted_TARGET_COLUMN_NAME.scores AS scores
FROM BQ_DATASET_NAME.BQ_PREDICTIONS_TABLE_NAME
```


`classes` 是潛在類別的清單，`scores` 是對應的信心分數。

**迴歸：**

```
SELECT predicted_TARGET_COLUMN_NAME.value,
predicted_TARGET_COLUMN_NAME.lower_bound,
predicted_TARGET_COLUMN_NAME.upper_bound
FROM BQ_DATASET_NAME.BQ_PREDICTIONS_TABLE_NAME
```


如果您啟用了特徵歸因，也可以在推論資料表中找到特徵歸因。如要存取某個特徵 <var translate="no">BQ_FEATURE_NAME</var> 的歸因，請執行下列查詢：

```sql
SELECT explanation.attributions[OFFSET(0)].featureAttributions.BQ_FEATURE_NAME FROM BQ_DATASET_NAME.BQ_PREDICTIONS_TABLE_NAME
  
```

*錯誤資料表*
資料表的名稱（<var translate="no">BQ_ERRORS_TABLE_NAME</var>）是在 `errors_` 後面加上批次推論工作開始的時間戳記所組成：`errors_TIMESTAMP`。如要擷取錯誤驗證資料表，請執行下列步驟：

1. 在控制台中，前往 BigQuery 頁面。

   [前往 BigQuery](https://console.cloud.google.com/bigquery)
2. 執行下列查詢：

   ```sql
   SELECT * FROM BQ_DATASET_NAME.BQ_ERRORS_TABLE_NAME
         
   ```

錯誤儲存在下列資料欄中：

- errors_<var translate="no">TARGET_COLUMN_NAME</var>.code
- errors_<var translate="no">TARGET_COLUMN_NAME</var>.message

### Cloud Storage


如果您將 Cloud Storage 指定為輸出目的地，批次推論請求的結果會以 CSV 物件的形式傳回，位於您指定值區中的新資料夾內。資料夾的名稱是您的模型名稱，前面加上「prediction-」，後面加上批次推論工作開始的時間戳記。您可以在模型的「批次推論」分頁中找到 Cloud Storage 資料夾名稱。
Cloud Storage 資料夾包含兩種物件：

- **推論物件**


  推論物件的名稱為 \`predictions_1.csv\`、\`predictions_2.csv\` 等，包含一個含有資料欄名稱的標頭列，以及針對每個傳回的推論各有一列。在推論物件中，Agent Platform 會傳回您的推論資料，並依據模型類型為推論結果建立一或多個新的資料欄：
  - **分類**：對於目標資料欄的每個可能值，結果中會新增一個名為 `TARGET_COLUMN_NAME_VALUE_score` 的資料欄。此資料欄包含該值的分數（即信心估計值）。
  - **迴歸**：該列的預測值會傳回在名為 `predicted_TARGET_COLUMN_NAME` 的資料欄中。CSV 輸出不會傳回預測區間。
- **錯誤物件**


  錯誤物件的名稱為 \`errors_1.csv\`、\`errors_2.csv\` 等，包含一個標頭列，以及針對輸入資料中 Agent Platform 無法為其傳回推論的每一列各有一列（例如，不可為空值的特徵為空值）。


注意：如果結果很大，系統會將其拆分為多個物件。


Cloud Storage 中傳回的批次推論結果不提供特徵歸因。

## 解讀推論結果

### 分類


分類模型會傳回信心分數。

信心分數表示模型將每個類別或標籤與測試項目建立關聯的強度。數字越高，模型認為應將該標籤套用至該項目的信心就越高。您可以自行決定信心分數要多高，才接受模型的結果。

<br />

### 迴歸


迴歸模型會傳回推論值。對於 BigQuery 目的地，迴歸模型還會傳回推論區間。推論區間提供一個數值範圍，模型有 95% 的信心認為實際結果落在該範圍內。

## 解讀解釋結果

如果您的批次推論結果儲存在 BigQuery 中，且您選擇啟用特徵歸因，您可以在推論資料表中找到特徵歸因值。


如要計算局部特徵重要性，首先會計算*基準推論分數*。基準值是根據訓練資料計算而得，數值特徵使用中位數，類別特徵使用眾數。根據基準值產生的推論就是*基準推論分數*。基準值是針對模型計算一次，且不會改變。


對於特定的推論，每個特徵的局部特徵重要性會告訴您，與基準推論分數相比，該特徵為結果增加了或減少了多少。所有特徵重要性值的總和，等於基準推論分數與推論結果之間的差異。


對於分類模型，分數永遠介於 0.0 與 1.0 之間（包含兩端）。因此，分類模型的局部特徵重要性值永遠介於 -1.0 與 1.0 之間（包含兩端）。
如需特徵歸因查詢範例與詳細資訊，請參閱[分類與迴歸的特徵歸因](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations.md.txt)。

<br />

## 後續步驟

- 瞭解如何[匯出模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular.md.txt)。
