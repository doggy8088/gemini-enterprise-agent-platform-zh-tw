---
title: "使用端對端 AutoML 表格工作流程取得批次預測"
original_title: "E2E AutoML Batch Predictions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-batch-predictions"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何使用 Google Cloud 控制台或 Agent Platform API，向已訓練好的 AutoML 分類或迴歸模型提出批次推論要求。

批次推論要求是非同步要求（相對於[線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-online-predictions.md.txt)，後者是同步要求）。您可以直接向模型資源要求批次推論，不必將模型部署至端點。對於表格資料，當您不需要立即取得回應，且想透過單一要求處理累積的資料時，請使用批次推論。

如要提出批次推論要求，請指定輸入來源與輸出格式，讓 Gemini Enterprise Agent Platform 儲存推論結果。

> [!NOTE]
> **注意：** 當您使用 Google Cloud 控制台建立批次推論時，為盡量縮短處理時間，建議您選擇與模型位於相同區域的輸入與輸出位置。如果您使用 API 建立批次推論，請將要求傳送至與輸入及輸出位置位於相同區域或地理位置鄰近的服務端點（例如 `https://us-central1-aiplatform.googleapis.com`）。

## 開始之前

提出批次推論要求之前，請先[訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt)模型。

## 輸入資料

批次推論要求的輸入資料，是模型用來進行推論的資料。對於分類或迴歸模型，您可以採用下列其中一種格式提供輸入資料：

- BigQuery 資料表
- Cloud Storage 中的 CSV 物件

建議您使用與訓練模型時相同的格式提供輸入資料。舉例來說，如果您使用 BigQuery 中的資料訓練模型，最好使用 BigQuery 資料表做為批次推論的輸入。由於 Gemini Enterprise Agent Platform 將所有 CSV 輸入欄位視為字串，因此混合使用訓練與輸入資料格式可能會造成錯誤。

您的資料來源必須包含表格資料，且包含訓練模型時使用的所有資料欄（順序不限）。您可以納入訓練資料中沒有的資料欄，或是訓練資料中有但未用於訓練的資料欄。這些額外的資料欄會包含在輸出中，但不會影響推論結果。

### 輸入資料需求

### BigQuery 資料表

如果您選擇 BigQuery 資料表做為輸入，必須確保符合下列條件：

- BigQuery 資料來源資料表的大小不得超過 100 GB。
- 如果資料表位於其他專案，您必須將 `BigQuery Data Editor` 角色授予該專案中的 Agent Platform 服務帳戶。

### CSV 檔案

如果您選擇 Cloud Storage 中的 CSV 物件做為輸入，必須確保符合下列條件：

- 資料來源必須以含有資料欄名稱的標頭列開頭。
- 每個資料來源物件的大小不得超過 10 GB。您可以納入多個檔案，總量上限為 100 GB。
- 如果 Cloud Storage 值區位於其他專案，您必須將 `Storage Object Creator` 角色授予該專案中的 Agent Platform 服務帳戶。
- 您必須將所有字串以雙引號（"）括住。

## 輸出格式

批次推論要求的輸出格式不必與輸入格式相同。舉例來說，如果您使用 BigQuery 資料表做為輸入，可以將結果輸出至 Cloud Storage 中的 CSV 物件。

## 向模型提出批次推論要求

如要提出批次推論要求，您可以使用 Google Cloud 控制台或 Agent Platform API。輸入資料來源可以是儲存在 Cloud Storage 值區中的 CSV 物件，或是 BigQuery 資料表。視您提交的輸入資料量而定，批次推論工作可能需要一些時間才能完成。

### Google Cloud 控制台

使用 Google Cloud 控制台要求批次推論。

1. 在 Google Cloud 控制台中，前往 Agent Platform 部分的「**批次推論**」頁面。

   [前往「批次推論」](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 按一下「**建立**」，開啟「**新增批次推論**」視窗。
3. 在「**定義批次推論**」部分，完成下列步驟：
   1. 輸入批次推論的名稱。
   2. 在「**模型名稱**」部分，選取要用於此次批次推論的模型名稱。
   3. 在「**版本**」部分，選取要用於此次批次推論的模型版本。
   4. 在「**選取來源**」部分，選取您的來源輸入資料是 Cloud Storage 上的 CSV 檔案，還是 BigQuery 中的資料表。
      - 對於 CSV 檔案，請指定 CSV 輸入檔案所在的 Cloud Storage 位置。
      - 對於 BigQuery 資料表，請指定資料表所在的專案 ID、BigQuery 資料集 ID，以及 BigQuery 資料表或檢視表 ID。
   5. 在「**輸出**」部分，選取「**CSV**」或「**BigQuery**」。
      - 對於 CSV，請指定 Gemini Enterprise Agent Platform 儲存輸出的 Cloud Storage 值區。
      - 對於 BigQuery，您可以指定專案 ID 或現有的資料集：
        - 如要指定專案 ID，請在「**Google Cloud 專案 ID**」欄位中輸入專案 ID。Gemini Enterprise Agent Platform 會為您建立新的輸出資料集。
        - 如要指定現有的資料集，請在「**Google Cloud 專案 ID**」欄位中輸入其 BigQuery 路徑，例如 `bq://projectid.datasetid`。
      - **選用**。您可以要求附帶解釋的推論（也稱為特徵歸因），瞭解模型如何得出推論。局部特徵重要性值會告訴您每個特徵對推論結果的貢獻程度。Agent Platform 推論中會透過 [Vertex Explainable AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations.md.txt) 納入特徵歸因。


        如要啟用特徵歸因，請選取「**為此模型啟用特徵歸因**」。這個選項僅適用於輸出目的地為 BigQuery 或 Cloud Storage 上的 JSONL 的情況。Cloud Storage 上的 CSV 不支援特徵歸因。
4. 選用：[**模型監控**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt)分析適用於批次推論，處於 [Preview](https://cloud.google.com/products/#product-launch-stages) 階段。如要瞭解如何將偏差偵測設定新增至批次推論工作，請參閱[必要條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/model-monitoring-batch-predictions.md.txt#prerequisites)。
   1. 按一下切換開關，開啟「**為此次批次推論啟用模型監控**」。
   2. 選取「**訓練資料來源**」。輸入您選取的訓練資料來源的資料路徑或位置。
   3. 選用：在「**快訊門檻**」下方，指定觸發快訊的門檻。
   4. 在「**通知電子郵件**」部分，輸入一或多個以半形逗號分隔的電子郵件地址，當模型超過快訊門檻時接收快訊。
   5. 選用：在「**通知管道**」部分，新增 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/support/notification-options.md.txt) 管道，當模型超過快訊門檻時接收快訊。您可以選取現有的 Cloud Monitoring 管道，或按一下「**管理通知管道**」建立新的管道。控制台支援 PagerDuty、Slack 和 Pub/Sub 通知管道。
5. 按一下「**建立**」。

### API：BigQuery

### REST


您可以使用
[batchPredictionJobs.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs/create.md.txt)
方法要求批次預測。


使用任何要求資料之前，請先完成下列取代：

- <var translate="no">LOCATION_ID</var>：模型儲存位置與批次推論工作執行所在的區域。例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var translate="no">BATCH_JOB_NAME</var>：批次工作的顯示名稱
- <var translate="no">MODEL_ID</var>：要用於推論的模型 ID
- <var translate="no">INPUT_URI</var>：BigQuery 資料來源的參照。格式如下：

  ```
  bq://bqprojectId.bqDatasetId.bqTableId
  ```
- <var translate="no">OUTPUT_URI</var>：BigQuery 目的地（推論寫入的位置）的參照。請指定專案 ID，並可**選用**現有的資料集 ID。如果您只指定專案 ID，Agent Platform 會為您建立新的輸出資料集。請使用下列格式：

  ```
  bq://bqprojectId.bqDatasetId
  ```
- <var translate="no">MACHINE_TYPE</var>：要用於此次批次推論工作的機器資源。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。
- <var translate="no">STARTING_REPLICA_COUNT</var>：此次批次推論工作的起始節點數。節點數量可視負載需求增加或減少，最高不超過節點數上限，但絕不會低於此數字。
- <var translate="no">MAX_REPLICA_COUNT</var>：此次批次推論工作的節點數上限。節點數量可視負載需求增加或減少，但絕不會超過上限。選用，預設值為 10。
- <var translate="no">GENERATE_EXPLANATION</var>：您可以要求附帶解釋的推論（也稱為特徵歸因），瞭解模型如何得出推論。局部特徵重要性值會告訴您每個特徵對推論結果的貢獻程度。Agent Platform 推論中會透過 [Vertex Explainable AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations.md.txt) 納入特徵歸因。


  預設值為 *false*。設為 *true* 可啟用特徵歸因。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs
```


要求 JSON 內文：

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

如要傳送要求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，然後執行下列指令：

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


嘗試此範例之前，請先按照 [使用用戶端程式庫快速入門 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

在下列範例中，將 <var translate="no">INSTANCES_FORMAT</var> 與 <var translate="no">PREDICTIONS_FORMAT</var> 取代為 \`bigquery\`。如要瞭解如何取代其他預留位置，請參閱本節的 \`REST \& CMD LINE\` 分頁。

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

在下列範例中，將 \`instances_format\` 與 \`predictions_format\` 參數設為 \`"bigquery"\`。如要瞭解如何設定其他參數，請參閱本節的 \`REST \& CMD LINE\` 分頁。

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
方法要求批次預測。


使用任何要求資料之前，請先完成下列取代：

- <var translate="no">LOCATION_ID</var>：模型儲存位置與批次推論工作執行所在的區域。例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：
- <var translate="no">BATCH_JOB_NAME</var>：批次工作的顯示名稱
- <var translate="no">MODEL_ID</var>：要用於推論的模型 ID
- <var translate="no">URI</var>：含有訓練資料的 Cloud Storage 值區的路徑（URI）。可以有多個。每個 URI 的格式如下：

  ```
  gs://bucketName/pathToFileName
  ```
- <var translate="no">OUTPUT_URI_PREFIX</var>：推論寫入位置的 Cloud Storage 目的地路徑。Agent Platform 會將批次推論寫入此路徑下有時間戳記的子目錄。請將此值設為格式如下的字串：

  ```
  gs://bucketName/pathToOutputDirectory
  ```
- <var translate="no">MACHINE_TYPE</var>：要用於此次批次推論工作的機器資源。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。
- <var translate="no">STARTING_REPLICA_COUNT</var>：此次批次推論工作的起始節點數。節點數量可視負載需求增加或減少，最高不超過節點數上限，但絕不會低於此數字。
- <var translate="no">MAX_REPLICA_COUNT</var>：此次批次推論工作的節點數上限。節點數量可視負載需求增加或減少，但絕不會超過上限。選用，預設值為 10。
- <var translate="no">GENERATE_EXPLANATION</var>：您可以要求附帶解釋的推論（也稱為特徵歸因），瞭解模型如何得出推論。局部特徵重要性值會告訴您每個特徵對推論結果的貢獻程度。Agent Platform 推論中會透過 [Vertex Explainable AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations.md.txt) 納入特徵歸因。


  預設值為 *false*。設為 *true* 可啟用特徵歸因。這個選項僅適用於輸出目的地為 JSONL 的情況。Cloud Storage 上的 CSV 不支援特徵歸因。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs
```


要求 JSON 內文：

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

如要傳送要求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，然後執行下列指令：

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

Gemini Enterprise Agent Platform 會將批次推論的輸出傳送至您指定的目的地，可以是 BigQuery 或 Cloud Storage。

### BigQuery

*輸出資料集*

如果您使用 BigQuery，批次推論的輸出會儲存在輸出資料集中。如果您已向 Gemini Enterprise Agent Platform 提供資料集，該資料集的名稱（<var translate="no">BQ_DATASET_NAME</var>）就是您先前提供的名稱。如果您未提供輸出資料集，Gemini Enterprise Agent Platform 會為您建立一個。您可以透過下列步驟找到其名稱（<var translate="no">BQ_DATASET_NAME</var>）：

1. 在 Google Cloud 控制台中，前往 Gemini Enterprise Agent Platform「**批次推論**」頁面。

   [前往「批次推論」](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 選取您建立的推論。
3. 輸出資料集會顯示在「**匯出位置**」中。資料集名稱的格式如下：`prediction_MODEL_NAME_TIMESTAMP`

*輸出資料表*


輸出資料集包含下列三種輸出資料表中的一或多種：

- 預測資料表


  此資料表會針對輸入資料中每個要求推論的資料列（亦即 <var translate="no">TARGET_COLUMN_NAME</var> = null 的資料列）包含一個資料列。
- 錯誤資料表


  此資料表會針對批次推論期間遇到的每個非重大錯誤包含一個資料列。每個非重大錯誤會對應輸入資料中 Agent Platform 無法傳回預測結果的一個資料列。

*預測資料表*


資料表的名稱（<var translate="no">BQ_PREDICTIONS_TABLE_NAME</var>）是將 \`predictions_\` 加上批次推論工作開始時的時間戳記所組成：`predictions_TIMESTAMP`

如要擷取推論，請前往 BigQuery 頁面。

[前往 BigQuery](https://console.cloud.google.com/bigquery)
查詢的格式取決於您的模型類型：

**分類：**

```sql
SELECT predicted_TARGET_COLUMN_NAME.classes AS classes,
predicted_TARGET_COLUMN_NAME.scores AS scores
FROM BQ_DATASET_NAME.BQ_PREDICTIONS_TABLE_NAME
```


`classes` 是可能類別的清單，`scores` 則是對應的信心分數。

**迴歸：**

```
SELECT predicted_TARGET_COLUMN_NAME.value
FROM BQ_DATASET_NAME.BQ_PREDICTIONS_TABLE_NAME
```


如果您的模型使用機率推論，`predicted_TARGET_COLUMN_NAME.value` 會包含最佳化目標的最小值。舉例來說，如果您的最佳化目標是 `minimize-rmse`，`predicted_TARGET_COLUMN_NAME.value` 會包含平均值。如果是 `minimize-mae`，`predicted_TARGET_COLUMN_NAME.value` 會包含中位數。

如果您的模型使用附帶分位數的機率推論，Gemini Enterprise Agent Platform 除了提供最佳化目標的最小值之外，還會提供分位數值與推論。分位數值是在模型訓練期間設定。分位數推論是與分位數值相關聯的推論值。


如果您啟用了特徵歸因，也可以在預測資料表中找到。如要存取某個特徵 <var translate="no">BQ_FEATURE_NAME</var> 的歸因，請執行下列查詢：

```sql
SELECT explanation.attributions[OFFSET(0)].featureAttributions.BQ_FEATURE_NAME FROM BQ_DATASET_NAME.BQ_PREDICTIONS_TABLE_NAME
  
```

*錯誤資料表*
資料表的名稱（<var translate="no">BQ_ERRORS_TABLE_NAME</var>）是將 `errors_` 加上批次推論工作開始時的時間戳記所組成：`errors_TIMESTAMP`。如要擷取錯誤驗證資料表：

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


如果您將 Cloud Storage 指定為輸出目的地，批次推論要求的結果會以 CSV 物件的形式，傳回至您指定值區中的新資料夾。資料夾名稱是您的模型名稱，前面加上「prediction-」，後面加上批次推論工作開始時的時間戳記。您可以在模型的「**批次預測**」分頁中找到 Cloud Storage 資料夾名稱。
Cloud Storage 資料夾包含兩種物件：

- **預測物件**


  推論物件的名稱為 \`predictions_1.csv\`、\`predictions_2.csv\` 等。這些物件包含含有資料欄名稱的標頭列，以及每個傳回推論的資料列。在推論物件中，Agent Platform 會傳回您的推論資料，並依據您的模型類型，建立一或多個新的推論結果資料欄：
  - **分類**：針對目標資料欄的每個可能值，結果中會新增一個名為 `TARGET_COLUMN_NAME_VALUE_score` 的資料欄。此資料欄包含該值的分數，也就是信心估計值。
  - **迴歸**：該資料列的預測值會傳回至名為 `predicted_TARGET_COLUMN_NAME` 的資料欄。CSV 輸出不會傳回預測區間。
- **錯誤物件**


  錯誤物件的名稱為 \`errors_1.csv\`、\`errors_2.csv\` 等。這些物件包含標頭列，以及輸入資料中 Agent Platform 無法傳回推論的每個資料列（例如不可為空值的特徵為空值時）。


注意：如果結果很大，會將其拆分為多個物件。


特徵歸因不適用於以 Cloud Storage 傳回的批次推論結果。

## 解讀推論結果

### 分類


分類模型會傳回信心分數。

信心分數傳達模型將每個類別或標籤與測試項目關聯的強度。數字越高，模型對該項目應套用此標籤的信心就越高。您自行決定信心分數必須高到什麼程度，才接受模型的結果。

<br />

### 迴歸


迴歸模型會傳回推論值。

如果您的模型使用機率推論，`value` 欄位會包含最佳化目標的最小值。舉例來說，如果您的最佳化目標是 `minimize-rmse`，`value` 欄位會包含平均值。如果是 `minimize-mae`，`value` 欄位會包含中位數。

如果您的模型使用附帶分位數的機率推論，Gemini Enterprise Agent Platform 除了提供最佳化目標的最小值之外，還會提供分位數值與推論。分位數值是在模型訓練期間設定。分位數推論是與分位數值相關聯的推論值。

<br />

## 解讀解釋結果

如果您的批次推論結果儲存在 BigQuery 中，且您選擇啟用特徵歸因，請在推論資料表中找出特徵歸因值。


如要計算局部特徵重要性，首先會計算*基準推論分數*。基準值是根據訓練資料計算得出，數值特徵使用中位數，類別特徵使用眾數。根據基準值產生的推論就是*基準推論分數*。基準值是針對模型計算一次，且不會改變。


對於特定推論，每個特徵的局部特徵重要性會告訴您，相較於基準推論分數，該特徵為結果增加了或減少了多少。所有特徵重要性值的總和，等於基準推論分數與推論結果之間的差值。


對於分類模型，分數一律介於 0.0 至 1.0 之間（含兩端）。因此，分類模型的局部特徵重要性值一律介於 -1.0 至 1.0 之間（含兩端）。
如需特徵歸因查詢範例並進一步瞭解，請參閱[分類與迴歸的特徵歸因](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations.md.txt)。

<br />

## 後續步驟

- 瞭解如何[匯出模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular.md.txt)。
- 瞭解[批次推論的定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices)。
