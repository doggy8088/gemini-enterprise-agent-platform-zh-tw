---
title: "取得預測結果"
original_title: "Get predictions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁說明如何使用已訓練的預測模型來建立預測。

如要建立預測，請直接向預測模型發出批次推論請求。請指定輸入來源與輸出位置，以儲存預測結果。

使用 AutoML 進行預測與端點部署或線上推論不相容。如要向預測模型請求線上推論，請使用[預測表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting.md.txt)。

您可以請求附帶說明的推論（也稱為特徵歸因），瞭解模型如何得出推論。本機特徵重要性值會告訴您每個特徵對推論結果的貢獻程度。概念總覽請參閱[預測的特徵歸因](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-explanations.md.txt)。

## 事前準備

建立預測之前，請先訓練預測模型。詳情請參閱[訓練預測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt)。

## 輸入資料


批次推論請求的輸入資料，就是模型用來建立預測的資料。您可以透過下列兩種格式之一提供輸入資料：

- Cloud Storage 中的 CSV 物件
- BigQuery 資料表

建議您使用與訓練模型時相同的格式作為輸入資料。舉例來說，如果您使用 BigQuery 中的資料來訓練模型，最好使用 BigQuery 資料表作為批次推論的輸入。由於 Gemini Enterprise Agent Platform 會將所有 CSV 輸入欄位視為字串，混合訓練資料與輸入資料格式可能會導致錯誤。

您的資料來源必須包含表格資料，其中包含用來訓練模型的所有欄位（順序不限）。您可以加入訓練資料中沒有的欄位，或是訓練資料中有但未用於訓練的欄位。這些額外的欄位會包含在輸出中，但不會影響預測結果。

<br />

### 輸入資料需求


預測模型的輸入必須符合下列需求：

- 時間欄位中的所有值都必須存在且有效。
- 推論請求中使用的所有欄位都必須出現在輸入資料中。當欄位為空或不存在時，Agent Platform 會自動填補資料。
- 輸入資料與訓練資料的資料頻率必須相符。如果時間序列中有缺漏的資料列，您必須依照適當的領域知識手動插入這些資料列。
- 含有重複時間戳記的時間序列會從推論中移除。如要納入這些資料列，請移除重複的時間戳記。
- 請為每個時間序列提供歷史資料以進行預測。為獲得最準確的預測，資料量應等於模型訓練期間設定的上下文視窗。舉例來說，如果上下文視窗為 14 天，請提供至少 14 天的歷史資料。如果提供的資料較少，Agent Platform 會以空值填補資料。
- 預測會從時間序列（按時間排序）中目標欄位值為空值的第一個資料列開始。空值在時間序列中必須是連續的。舉例來說，如果目標欄位按時間排序，單一時間序列中不能出現類似 `1`、`2`、`null`、`3`、`4`、`null`、`null` 的情況。對於 CSV 檔案，Gemini Enterprise Agent Platform 會將空字串視為空值；對於 BigQuery，系統原生支援空值。

<br />

### BigQuery 資料表


如果您選擇 BigQuery 資料表作為輸入，請務必確認下列事項：

- BigQuery 資料來源資料表的大小不得超過 100 GB。
- 如果資料表位於其他專案，您必須在該專案中將 `BigQuery Data Editor` 角色授予 Agent Platform 服務帳戶。

<br />

### CSV 檔案


如果您選擇 Cloud Storage 中的 CSV 物件作為輸入，請務必確認下列事項：

- 資料來源必須以包含欄位名稱的標頭列開頭。
- 每個資料來源物件的大小不得超過 10 GB。您可以加入多個檔案，總量上限為 100 GB。
- 如果 Cloud Storage 值區位於其他專案，您必須在該專案中將 `Storage Object Creator` 角色授予 Agent Platform 服務帳戶。
- 您必須將所有字串以雙引號（"）括起來。

<br />

## 輸出格式

批次推論請求的輸出格式不一定要與輸入格式相同。舉例來說，如果您使用 BigQuery 資料表作為輸入，可以將預測結果輸出到 Cloud Storage 中的 CSV 物件。

## 向模型發出批次推論請求

如要發出批次推論請求，您可以使用 Google Cloud 主控台或 Agent Platform API。輸入資料來源可以是儲存在 Cloud Storage 值區中的 CSV 物件，或是 BigQuery 資料表。視您提交的輸入資料量而定，批次推論工作可能需要一些時間才能完成。

### Google Cloud 主控台

使用 Google Cloud 主控台來請求批次推論。

1. 在 Google Cloud 主控台的 Agent Platform 專區中，前往「批次推論」頁面。

   [前往「批次推論」頁面](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 按一下「建立」，開啟「新增批次推論」視窗。
3. 在「定義批次推論」中，完成下列步驟：
   1. 輸入批次推論的名稱。
   2. 在「模型名稱」中，選取要用於這次批次推論的模型名稱。
   3. 在「版本」中，選取模型的版本。
   4. 在「選取來源」中，選取來源輸入資料是 Cloud Storage 上的 CSV 檔案，還是 BigQuery 中的資料表。
      - 如果是 CSV 檔案，請指定 CSV 輸入檔案所在的 Cloud Storage 位置。
      - 如果是 BigQuery 資料表，請指定資料表所在的專案 ID、BigQuery 資料集 ID，以及 BigQuery 資料表或檢視表 ID。
   5. 在「批次推論輸出」中，選取「CSV」或「BigQuery」。
      - 如果是 CSV，請指定 Gemini Enterprise Agent Platform 儲存輸出的 Cloud Storage 值區。
      - 如果是 BigQuery，您可以指定專案 ID 或現有的資料集：
        - 如要指定專案 ID，請在「Google Cloud 專案 ID」欄位中輸入專案 ID。Gemini Enterprise Agent Platform 會為您建立新的輸出資料集。
        - 如要指定現有的資料集，請在「Google Cloud 專案 ID」欄位中輸入其 BigQuery 路徑，例如 `bq://projectid.datasetid`。
      - **選用。**如果輸出目的地是 BigQuery 或 Cloud Storage 上的 JSONL，除了推論之外，您還可以啟用特徵歸因。如要這麼做，請選取「為這個模型啟用特徵歸因」。Cloud Storage 上的 CSV 不支援特徵歸因。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-explanations.md.txt)。
4. 選用：批次推論的 [**Model Monitoring**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt) 分析功能已推出 [Preview](https://cloud.google.com/products/#product-launch-stages)。如要在批次推論工作中加入偏差偵測設定，請參閱[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/model-monitoring-batch-predictions.md.txt#prerequisites)。
   1. 按一下以切換開啟「為這次批次推論啟用模型監控」。
   2. 選取「訓練資料來源」。輸入您選取的訓練資料來源的資料路徑或位置。
   3. 選用：在「快訊門檻」下方，指定觸發快訊的門檻。
   4. 在「通知電子郵件」中，輸入一或多個以半形逗號分隔的電子郵件地址，當模型超出快訊門檻時接收快訊。
   5. 選用：在「通知管道」中，加入 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/support/notification-options.md.txt) 管道，當模型超出快訊門檻時接收快訊。您可以選取現有的 Cloud Monitoring 管道，或按一下「管理通知管道」來建立新的管道。主控台支援 PagerDuty、Slack 與 Pub/Sub 通知管道。
5. 按一下「建立」。

### API：BigQuery

### REST


您可以使用
[batchPredictionJobs.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs/create.md.txt)
方法來請求批次推論。


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：模型儲存與批次推論工作執行的區域。例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var translate="no">BATCH_JOB_NAME</var>：批次工作的顯示名稱
- <var translate="no">MODEL_ID</var>：要用於推論的模型的 ID
- <var translate="no">INPUT_URI</var>：BigQuery 資料來源的參照。格式如下：

  ```
  bq://bqprojectId.bqDatasetId.bqTableId
  ```
- <var translate="no">OUTPUT_URI</var>：BigQuery 目的地（推論寫入的位置）的參照。請指定專案 ID，並**視需要**指定現有的資料集 ID。請使用下列格式：

  ```
  bq://bqprojectId.bqDatasetId
  ```
  如果您只指定專案 ID，Agent Platform 會為您建立新的輸出資料集。請使用下列格式：

  ```
  bq://bqprojectId
  ```
- <var translate="no">GENERATE_EXPLANATION</var>：預設值為 *false*。設為 *true* 可啟用特徵歸因。詳情請參閱[預測的特徵歸因](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-explanations.md.txt)。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs
```


請求 JSON 主體：

```
{
  "displayName": "BATCH_JOB_NAME",
  "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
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
  "generate_explanation": GENERATE_EXPLANATION
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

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

您應該會收到類似下列的 JSON 回應：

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
  "outputInfo": {
    "bigqueryOutputDataset": "bq://12345.reg_model_2020_10_02_06_04
  }
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-09-30T02:58:44.341643Z",
  "updateTime": "2020-09-30T02:58:44.341643Z",
}
```

### Java


在試用這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定操作說明進行設定。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

在下列範例中，請將 <var translate="no">INSTANCES_FORMAT</var> 與 <var translate="no">PREDICTIONS_FORMAT</var> 替換為 \`bigquery\`。如要瞭解如何替換其他預留位置，請參閱本節的 \`REST \& CMD LINE\` 分頁。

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

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def create_batch_prediction_job_bigquery_sample(
        project: str,
        location: str,
        model_resource_name: str,
        job_display_name: str,
        bigquery_source: str,
        bigquery_destination_prefix: str,
        sync: bool = True,
    ):
        aiplatform.init(project=project, location=location)

        my_model = aiplatform.Model(model_resource_name)

        batch_prediction_job = my_model.batch_predict(
            job_display_name=job_display_name,
            bigquery_source=bigquery_source,
            bigquery_destination_prefix=bigquery_destination_prefix,
            sync=sync,
        )

        batch_prediction_job.wait()

        print(batch_prediction_job.display_name)
        print(batch_prediction_job.resource_name)
        print(batch_prediction_job.state)
        return batch_prediction_job

### API：Cloud Storage

### REST


您可以使用
[batchPredictionJobs.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs/create.md.txt)
方法來請求批次推論。


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：模型儲存與批次推論工作執行的區域。例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：
- <var translate="no">BATCH_JOB_NAME</var>：批次工作的顯示名稱
- <var translate="no">MODEL_ID</var>：要用於推論的模型的 ID
- <var translate="no">URI</var>：包含訓練資料的 Cloud Storage 值區路徑（URI）。可以有多個。每個 URI 的格式如下：

  ```
  gs://bucketName/pathToFileName
  ```
- <var translate="no">OUTPUT_URI_PREFIX</var>：Cloud Storage 目的地的路徑，推論會寫入該處。Agent Platform 會將批次推論寫入這個路徑下有時間戳記的子目錄中。請將這個值設為下列格式的字串：

  ```
  gs://bucketName/pathToOutputDirectory
  ```
- <var translate="no">GENERATE_EXPLANATION</var>：預設值為 *false*。設為 *true* 可啟用特徵歸因。這個選項僅適用於輸出目的地為 JSONL 的情況。Cloud Storage 上的 CSV 不支援特徵歸因。詳情請參閱[預測的特徵歸因](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-explanations.md.txt)。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs
```


請求 JSON 主體：

```
{
  "displayName": "BATCH_JOB_NAME",
  "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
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
  "generate_explanation": GENERATE_EXPLANATION
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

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

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs/67890",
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
  }
  "outputInfo": {
    "gcsOutputDataset": "OUTPUT_URI_PREFIX/prediction-batch_job_1 202005291958-2020-09-30T02:58:44.341643Z"
  }
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-09-30T02:58:44.341643Z",
  "updateTime": "2020-09-30T02:58:44.341643Z",
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def create_batch_prediction_job_sample(
        project: str,
        location: str,
        model_resource_name: str,
        job_display_name: str,
        gcs_source: Union[str, Sequence[str]],
        gcs_destination: str,
        sync: bool = True,
    ):
        aiplatform.init(project=project, location=location)

        my_model = aiplatform.Model(model_resource_name)

        batch_prediction_job = my_model.batch_predict(
            job_display_name=job_display_name,
            gcs_source=gcs_source,
            gcs_destination_prefix=gcs_destination,
            sync=sync,
        )

        batch_prediction_job.wait()

        print(batch_prediction_job.display_name)
        print(batch_prediction_job.resource_name)
        print(batch_prediction_job.state)
        return batch_prediction_job

## 擷取批次推論結果

Gemini Enterprise Agent Platform 會將批次推論的輸出傳送到您指定的目的地。這個目的地可以是 BigQuery 或 Cloud Storage。

Cloud Storage 不支援特徵歸因的輸出。

### BigQuery

### 輸出資料集


如果您使用 BigQuery，批次推論的輸出會儲存在輸出資料集中。如果您曾向 Gemini Enterprise Agent Platform 提供資料集，資料集的名稱（<var translate="no">BQ_DATASET_NAME</var>）就是您先前提供的名稱。如果您未提供輸出資料集，Gemini Enterprise Agent Platform 會為您建立一個。您可以透過下列步驟找到它的名稱（<var translate="no">BQ_DATASET_NAME</var>）：

1. 在 Google Cloud 主控台中，前往 Gemini Enterprise Agent Platform「批次推論」頁面。

   [前往「批次推論」頁面](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 選取您建立的推論。
3. 輸出資料集會顯示在「匯出位置」中。資料集名稱的格式如下：`prediction_MODEL_NAME_TIMESTAMP`

<br />

### 輸出資料表


輸出資料集包含下列三個輸出資料表中的一或多個：

- 推論資料表


  這個資料表會為輸入資料中每個要求推論的資料列包含一個資料列（也就是 <var translate="no">TARGET_COLUMN_NAME</var> = null 的資料列）。舉例來說，如果您的輸入包含目標欄位（例如未來 14 天的銷售量）的 14 個空值項目，推論請求會傳回 14 個資料列，也就是每天的銷售數字。如果推論請求超出模型的預測範圍，Gemini Enterprise Agent Platform 只會傳回預測範圍內的推論。
- 錯誤驗證資料表


  這個資料表會為批次推論前彙總階段遇到的每個非重大錯誤包含一個資料列。每個非重大錯誤都對應到輸入資料中 Agent Platform 無法傳回預測的一個資料列。
- 錯誤資料表


  這個資料表會為批次推論期間遇到的每個非重大錯誤包含一個資料列。每個非重大錯誤都對應到輸入資料中 Agent Platform 無法傳回預測的一個資料列。

<br />

### 預測資料表


資料表的名稱（<var translate="no">BQ_PREDICTIONS_TABLE_NAME</var>）是將 \`predictions_\` 附加批次推論工作開始的時間戳記所組成：`predictions_TIMESTAMP`


如要擷取推論資料表：

1. 在主控台中，前往 BigQuery 頁面。
   [前往 BigQuery](https://console.cloud.google.com/bigquery)
2. 執行下列查詢：

   ```sql
   SELECT * FROM BQ_DATASET_NAME.BQ_PREDICTIONS_TABLE_NAME
         
   ```


Gemini Enterprise Agent Platform 會將推論儲存在 `predicted_TARGET_COLUMN_NAME.value` 欄位中。


如果您[使用 Temporal Fusion Transformer (TFT) 訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters#training-methods)，可以在 `predicted_TARGET_COLUMN_NAME.tft_feature_importance` 欄位中找到 TFT 可解釋性輸出。

這個欄位會再細分為下列項目：

- `context_columns`：預測特徵，其[上下文視窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)值會作為 TFT 長短期記憶（LSTM）編碼器的輸入。
- `context_weights`：與 `context_columns` 相關的特徵重要性權重，適用於預測的執行個體。
- `horizon_columns`：預測特徵，其[預測範圍](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)值會作為 TFT 長短期記憶（LSTM）解碼器的輸入。
- `horizon_weights`：與 `horizon_columns` 相關的特徵重要性權重，適用於預測的執行個體。
- `attribute_columns`：預測特徵，這些特徵是[時間不變](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)的。
- `attribute_weights`：與 `attribute_columns` 相關的權重。


如果您的模型[針對分位數損失進行最佳化](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#optimization-objectives)，且分位數集合包含中位數，`predicted_TARGET_COLUMN_NAME.value` 就是中位數的推論值。否則，`predicted_TARGET_COLUMN_NAME.value` 就是集合中最低的分位數的推論值。舉例來說，如果您的分位數集合是 `[0.1, 0.5, 0.9]`，`value` 就是分位數 `0.5` 的推論。如果您的分位數集合是 `[0.1, 0.9]`，`value` 就是分位數 `0.1` 的推論。


此外，Gemini Enterprise Agent Platform 會將分位數值與推論儲存在下列欄位中：

- `predicted_TARGET_COLUMN_NAME.quantile_values`：分位數的值，在模型訓練期間設定。舉例來說，這些值可以是 `0.1`、`0.5` 與 `0.9`。
- `predicted_TARGET_COLUMN_NAME.quantile_predictions`：與分位數值相關的推論值。


如果您的模型使用機率推論，`predicted_TARGET_COLUMN_NAME.value` 會包含最佳化目標的最小化值。舉例來說，如果最佳化目標是 `minimize-rmse`，`predicted_TARGET_COLUMN_NAME.value` 會包含平均值。如果是 `minimize-mae`，`predicted_TARGET_COLUMN_NAME.value` 會包含中位數值。


如果您的模型使用附帶分位數的機率推論，Gemini Enterprise Agent Platform 會將分位數值與推論儲存在下列欄位中：

- `predicted_TARGET_COLUMN_NAME.quantile_values`：分位數的值，在模型訓練期間設定。舉例來說，這些值可以是 `0.1`、`0.5` 與 `0.9`。
- `predicted_TARGET_COLUMN_NAME.quantile_predictions`：與分位數值相關的推論值。

如果您啟用了特徵歸因，也可以在推論資料表中找到這些歸因。如要存取某個特徵 <var translate="no">BQ_FEATURE_NAME</var> 的歸因，請執行下列查詢：

```sql
SELECT explanation.attributions[OFFSET(0)].featureAttributions.BQ_FEATURE_NAME FROM BQ_DATASET_NAME.BQ_PREDICTIONS_TABLE_NAME
  
```

詳情請參閱[預測的特徵歸因](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-explanations.md.txt)。

<br />

### 錯誤驗證資料表


資料表的名稱（<var translate="no">BQ_ERRORS_VALIDATION_TABLE_NAME</var>）是將 \`errors_validation\` 附加批次推論工作開始的時間戳記所組成：`errors_validation_TIMESTAMP`
如要擷取錯誤驗證資料表：

1. 在主控台中，前往 BigQuery 頁面。
   [前往 BigQuery](https://console.cloud.google.com/bigquery)
2. 執行下列查詢：

   ```sql
   SELECT * FROM BQ_DATASET_NAME.BQ_ERRORS_VALIDATION_TABLE_NAME
         
   ```

錯誤訊息儲存在下列欄位中：

- errors_<var translate="no">TARGET_COLUMN_NAME</var>

<br />

### 錯誤資料表


資料表的名稱（<var translate="no">BQ_ERRORS_TABLE_NAME</var>）是將 \`errors_\` 附加批次推論工作開始的時間戳記所組成：`errors_TIMESTAMP`
如要擷取錯誤驗證資料表：

1. 在主控台中，前往 BigQuery 頁面。
   [前往 BigQuery](https://console.cloud.google.com/bigquery)
2. 執行下列查詢：

   ```sql
   SELECT * FROM BQ_DATASET_NAME.BQ_ERRORS_TABLE_NAME
         
   ```

錯誤儲存在下列欄位中：

- errors_<var translate="no">TARGET_COLUMN_NAME</var>.code
- errors_<var translate="no">TARGET_COLUMN_NAME</var>.message

<br />

### Cloud Storage


如果您將 Cloud Storage 指定為輸出目的地，批次推論請求的結果會以 CSV 物件的形式，傳回至您指定的值區中的新資料夾。資料夾的名稱是模型名稱，前面加上「prediction-」，後面加上批次推論工作開始的時間戳記。您可以在模型的「批次預測」分頁中找到 Cloud Storage 資料夾名稱。
Cloud Storage 資料夾包含兩種物件：

- **推論物件**


  推論物件的名稱為 \`predictions_1.csv\`、\`predictions_2.csv\` 等。它們包含一個標頭列（欄位名稱）以及每個傳回的預測各一個資料列。推論值的數量取決於推論輸入與預測範圍。舉例來說，如果您的輸入包含目標欄位（例如未來 14 天的銷售量）的 14 個空值項目，推論請求會傳回 14 個資料列，也就是每天的銷售數字。如果推論請求超出模型的預測範圍，Gemini Enterprise Agent Platform 只會傳回預測範圍內的推論。


  預測值會傳回在名為 \`predicted_<var translate="no">TARGET_COLUMN_NAME</var>\` 的欄位中。對於分位數預測，輸出欄位會以 JSON 格式包含分位數推論與分位數值。
- **錯誤物件**


  錯誤物件的名稱為 \`errors_1.csv\`、\`errors_2.csv\` 等。它們包含一個標頭列，以及輸入資料中 Agent Platform 無法傳回預測的每個資料列各一個資料列（例如，不可為空值的特徵為空值時）。


注意：如果結果很大，系統會將其分割為多個物件。

## BigQuery 中的範例特徵歸因查詢

### 範例 1：判斷單一推論的歸因


請思考下列問題：

*某項產品的廣告在特定門市於 11 月 24 日讓預測銷售量增加了多少？*

對應的查詢如下：

```sql
SELECT
  * EXCEPT(explanation, predicted_sales),
  ROUND(predicted_sales.value, 2) AS predicted_sales,
  ROUND(
    explanation.attributions[OFFSET(0)].featureAttributions.advertisement,
    2
  ) AS attribution_advertisement
FROM
  `project.dataset.predictions`
WHERE
  product = 'product_0'
  AND store = 'store_0'
  AND date = '2019-11-24'
```

<br />

### 範例 2：判斷全域特徵重要性


請思考下列問題：

*每個特徵對整體預測銷售量的貢獻程度為何？*

您可以彙總本機特徵重要性歸因，手動計算全域特徵重要性。對應的查詢如下：

```sql
WITH

/*
* Aggregate from (id, date) level attributions to global feature importance.
*/
attributions_aggregated AS (
 SELECT
   SUM(ABS(attributions.featureAttributions.date)) AS date,
   SUM(ABS(attributions.featureAttributions.advertisement)) AS advertisement,
   SUM(ABS(attributions.featureAttributions.holiday)) AS holiday,
   SUM(ABS(attributions.featureAttributions.sales)) AS sales,
   SUM(ABS(attributions.featureAttributions.store)) AS store,
   SUM(ABS(attributions.featureAttributions.product)) AS product,
 FROM
   project.dataset.predictions,
   UNNEST(explanation.attributions) AS attributions

),

/*
* Calculate the normalization constant for global feature importance.
*/
attributions_aggregated_with_total AS (
 SELECT
   *,
   date + advertisement + holiday + sales + store + product AS total
 FROM
   attributions_aggregated
)

/*
* Calculate the normalized global feature importance.
*/
SELECT
 ROUND(date / total, 2) AS date,
 ROUND(advertisement / total, 2) AS advertisement,
 ROUND(holiday / total, 2) AS holiday,
 ROUND(sales / total, 2) AS sales,
 ROUND(store / total, 2) AS store,
 ROUND(product / total, 2) AS product,
FROM
 attributions_aggregated_with_total
```

<br />

## BigQuery 中的批次推論輸出範例


在一個酒類銷售範例資料集中，名為「Ida Grove」的城市中有四家門市：「Ida Grove Food Pride」、「Discount Liquors of Ida Grove」、「Casey's General Store #3757」與「Brew Ida Grove」。`store_name` 是「序列識別碼」，其中四家門市中有三家要求針對目標欄位 `sale_dollars` 進行推論。由於「Discount Liquors of Ida Grove」未要求預測，因此產生了驗證錯誤。

以下是用於推論的輸入資料集摘錄：
![預測的範例輸入資料集](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/images/forecasting-prediction-input.png)

以下是推論結果摘錄：
![預測結果範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/images/forecasting-prediction-results.png)

以下是驗證錯誤摘錄：
![驗證錯誤範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/images/forecasting-prediction-validation-error.png)

<br />

### 分位數損失最佳化模型的批次推論輸出範例


下列範例是分位數損失最佳化模型的批次推論輸出。在這個情境中，預測模型預測了每家門市未來 14 天的銷售量。
![分位數損失最佳化模型的批次推論輸出範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/images/forecasting-quantile-loss-sample-output.png)

分位數值顯示在 `predicted_Sales.quantile_values` 欄位中。在這個範例中，模型預測了 `0.1`、`0.5` 與 `0.9` 分位數的值。

推論值顯示在 `predicted_Sales.quantile_predictions` 欄位中。這是一個銷售值陣列，會對應到 `predicted_Sales.quantile_values` 欄位中的分位數值。在第一個資料列中，我們可以看到銷售值低於 `4484.04` 的機率是 10%。銷售值低於 `5615.64` 的機率是 50%。銷售值低於 `6853.29` 的機率是 90%。第一個資料列的推論以單一值表示，為 `5615.64`。

<br />
