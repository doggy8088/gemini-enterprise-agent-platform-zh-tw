---
title: "建立資料集"
original_title: "Create a dataset"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/create-dataset"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何從您的表格資料建立 Agent Platform 資料集，以便開始訓練預測模型。您可以使用 Google Cloud 主控台或 Agent Platform API 建立資料集。

## 事前準備

從表格資料建立 Agent Platform 資料集之前，請先[準備訓練資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data)。

## 建立空白資料集並關聯已準備好的資料

如要建立用於預測的機器學習模型，您必須擁有具有代表性的資料集合來進行訓練。請使用 Google Cloud 主控台或 API，將已準備好的資料關聯到資料集中。

建立資料集時，您也會將其與資料來源建立關聯。訓練資料可以是 Cloud Storage 中的 CSV 檔案，或是 BigQuery 中的資料表。如果資料來源位於其他專案，請務必[設定必要的權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#foreign-project)。


> [!NOTE]
> Cloud Storage 或 BigQuery 中的表格訓練資料不會匯入 Agent Platform。（從本機檔案匯入時，檔案會匯入 Cloud Storage。）使用表格資料建立資料集時，資料會與資料集建立關聯。在建立資料集之後，您對 Cloud Storage 或 BigQuery 中的資料來源所做的變更，會納入後續使用該資料集訓練的模型。建立資料集的快照會在模型訓練開始時拍攝。

<br />

### Google Cloud 主控台

1. 在 Google Cloud 主控台的 Agent Platform 專區中，前往「資料集」頁面。

   [前往「資料集」頁面](https://console.cloud.google.com/agent-platform/datasets)
2. 按一下「建立」，開啟建立資料集詳細資料頁面。
3. 修改「資料集名稱」欄位，建立描述性的資料集顯示名稱。
4. 選取「表格」分頁。
5. 選取「預測」目標。
6. 從「區域」下拉式清單中選取區域。
7. 按一下「建立」來建立空白資料集，並前往「來源」分頁。
8. 根據您的資料來源選擇下列其中一個選項。

   ### 電腦上的 CSV 檔案

   1. 按一下「從您的電腦上傳 CSV 檔案」。
   2. 按一下「選取檔案」，選擇要上傳到 Cloud Storage 值區的所有本機檔案。
   3. 在「選取 Cloud Storage 路徑」部分中，輸入 Cloud Storage 值區的路徑，或按一下「瀏覽」來選擇值區位置。

   ### Cloud Storage 中的 CSV 檔案

   1. 按一下「從 Cloud Storage 選取 CSV 檔案」。
   2. 在「從 Cloud Storage 選取 CSV 檔案」部分中，輸入 Cloud Storage 值區的路徑，或按一下「瀏覽」來選擇 CSV 檔案的位置。

   ### BigQuery 中的資料表或檢視表

   1. 按一下「從 BigQuery 選取資料表或檢視表」。
   2. 輸入輸入檔案的專案、資料集與資料表 ID。
9. 按一下「繼續」。

   您的資料來源已與資料集建立關聯。
10. 在「分析」分頁中，指定這個資料集的「時間戳記」欄位與[「序列識別碼」](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#data-structure)欄位。


    您也可以在訓練模型時指定這些欄位，但一般來說，預測資料集具有特定的時間與時間序列識別碼欄位，因此在資料集中指定這些欄位是最佳作法。

### API：CSV

### REST


您可以使用 [datasets.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/create.md.txt) 方法來建立資料集。


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：資料集儲存的區域。必須是[支援資料集資源的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#feature-availability)。例如 `us-central1`。
- <var translate="no">PROJECT</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var translate="no">DATASET_NAME</var>：資料集的顯示名稱。
- <var translate="no">METADATA_SCHEMA_URI</var>：目標的結構描述檔案 URI。`gs://google-cloud-aiplatform/schema/dataset/metadata/time_series_1.0.0.yaml`
- <var translate="no">URI</var>：包含訓練資料的 Cloud Storage 值區路徑（URI）。可以有多個。每個 URI 的格式如下：

  ```
  gs://GCSprojectId/bucketName/fileName
  ```
- <var translate="no">PROJECT_NUMBER</var>：您的專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets
```


請求 JSON 主體：

```
{
  "display_name": "DATASET_NAME",
  "metadata_schema_uri": "METADATA_SCHEMA_URI",
  "metadata": {
    "input_config": {
      "gcs_source": {
        "uri": [URI1, URI2, ...]
      }
    }
  }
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
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateDatasetOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-07-07T21:27:35.964882Z",
      "updateTime": "2020-07-07T21:27:35.964882Z"
    }
}

```

### Java


在試用這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定操作說明進行設定。


詳情請參閱 [Agent Platform Java API 參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.api.gax.longrunning.OperationFuture;
import com.google.cloud.aiplatform.v1.CreateDatasetOperationMetadata;
import com.google.cloud.aiplatform.v1.Dataset;
import com.google.cloud.aiplatform.v1.DatasetServiceClient;
import com.google.cloud.aiplatform.v1.DatasetServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class CreateDatasetTabularGcsSample {

  public static void main(String[] args)
      throws InterruptedException, ExecutionException, TimeoutException, IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String datasetDisplayName = "YOUR_DATASET_DISPLAY_NAME";
    String gcsSourceUri = "gs://YOUR_GCS_SOURCE_BUCKET/path_to_your_gcs_table/file.csv";
    ;
    createDatasetTableGcs(project, datasetDisplayName, gcsSourceUri);
  }

  static void createDatasetTableGcs(String project, String datasetDisplayName, String gcsSourceUri)
      throws IOException, ExecutionException, InterruptedException, TimeoutException {
    DatasetServiceSettings settings =
        DatasetServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (DatasetServiceClient datasetServiceClient = DatasetServiceClient.create(settings)) {
      String location = "us-central1";
      String metadataSchemaUri =
          "gs://google-cloud-aiplatform/schema/dataset/metadata/tables_1.0.0.yaml";
      LocationName locationName = LocationName.of(project, location);

      String jsonString =
          "{\"input_config\": {\"gcs_source\": {\"uri\": [\"" + gcsSourceUri + "\"]}}}";
      Value.Builder metaData = Value.newBuilder();
      JsonFormat.parser().merge(jsonString, metaData);

      Dataset dataset =
          Dataset.newBuilder()
              .setDisplayName(datasetDisplayName)
              .setMetadataSchemaUri(metadataSchemaUri)
              .setMetadata(metaData)
              .build();

      OperationFuture<Dataset, CreateDatasetOperationMetadata> datasetFuture =
          datasetServiceClient.createDatasetAsync(locationName, dataset);
      System.out.format("Operation name: %s\n", datasetFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      Dataset datasetResponse = datasetFuture.get(300, TimeUnit.SECONDS);

      System.out.println("Create Dataset Table GCS sample");
      System.out.format("Name: %s\n", datasetResponse.getName());
      System.out.format("Display Name: %s\n", datasetResponse.getDisplayName());
      System.out.format("Metadata Schema Uri: %s\n", datasetResponse.getMetadataSchemaUri());
      System.out.format("Metadata: %s\n", datasetResponse.getMetadata());
    }
  }
}
```

### Node.js


在試用這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定操作說明進行設定。


詳情請參閱 [Agent Platform Node.js API 參考文件](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const datasetDisplayName = 'YOUR_DATASET_DISPLAY_NAME';
// const gcsSourceUri = 'YOUR_GCS_SOURCE_URI';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Dataset Service Client library
const {DatasetServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const datasetServiceClient = new DatasetServiceClient(clientOptions);

async function createDatasetTabularGcs() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const metadata = {
    structValue: {
      fields: {
        inputConfig: {
          structValue: {
            fields: {
              gcsSource: {
                structValue: {
                  fields: {
                    uri: {
                      listValue: {
                        values: [{stringValue: gcsSourceUri}],
                      },
                    },
                  },
                },
              },
            },
          },
        },
      },
    },
  };
  // Configure the dataset resource
  const dataset = {
    displayName: datasetDisplayName,
    metadataSchemaUri:
      'gs://google-cloud-aiplatform/schema/dataset/metadata/tabular_1.0.0.yaml',
    metadata: metadata,
  };
  const request = {
    parent,
    dataset,
  };

  // Create dataset request
  const [response] = await datasetServiceClient.createDataset(request);
  console.log(`Long running operation : ${response.name}`);

  // Wait for operation to complete
  await response.promise();
  const result = response.result;

  console.log('Create dataset tabular gcs response');
  console.log(`\tName : ${result.name}`);
  console.log(`\tDisplay name : ${result.displayName}`);
  console.log(`\tMetadata schema uri : ${result.metadataSchemaUri}`);
  console.log(`\tMetadata : ${JSON.stringify(result.metadata)}`);
}
createDatasetTabularGcs();
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def create_and_import_dataset_time_series_gcs_sample(
        display_name: str,
        project: str,
        location: str,
        gcs_source: Union[str, List[str]],
    ):

        aiplatform.init(project=project, location=location)

        dataset = aiplatform.TimeSeriesDataset.create(
            display_name=display_name,
            gcs_source=gcs_source,
        )

        dataset.wait()

        print(f'\tDataset: "{dataset.display_name}"')
        print(f'\tname: "{dataset.resource_name}"')

### API：BigQuery

### REST


您可以使用
[datasets.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/create.md.txt)
方法來建立資料集。


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：資料集儲存的區域。必須是[支援資料集資源的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#feature-availability)。例如 `us-central1`。
- <var translate="no">PROJECT</var>：。
- <var translate="no">DATASET_NAME</var>：資料集的顯示名稱。
- <var translate="no">METADATA_SCHEMA_URI</var>：目標的結構描述檔案 URI。`gs://google-cloud-aiplatform/schema/dataset/metadata/time_series_1.0.0.yaml`
- <var translate="no">URI</var>：包含訓練資料的 BigQuery 資料表路徑。格式如下：

  ```
  bq://bqprojectId.bqDatasetId.bqTableId
  ```
- <var translate="no">PROJECT_NUMBER</var>：您的專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets
```


請求 JSON 主體：

```
{
  "display_name": "DATASET_NAME",
  "metadata_schema_uri": "METADATA_SCHEMA_URI",
  "metadata": {
    "input_config": {
      "bigquery_source" :{
        "uri": "URI
      }
    }
  }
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
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateDatasetOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-07-07T21:27:35.964882Z",
      "updateTime": "2020-07-07T21:27:35.964882Z"
    }
}

```

### Java


在試用這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定操作說明進行設定。


詳情請參閱 [Agent Platform Java API 參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.api.gax.longrunning.OperationFuture;
import com.google.cloud.aiplatform.v1.CreateDatasetOperationMetadata;
import com.google.cloud.aiplatform.v1.Dataset;
import com.google.cloud.aiplatform.v1.DatasetServiceClient;
import com.google.cloud.aiplatform.v1.DatasetServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class CreateDatasetTabularBigquerySample {

  public static void main(String[] args)
      throws InterruptedException, ExecutionException, TimeoutException, IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String bigqueryDisplayName = "YOUR_DATASET_DISPLAY_NAME";
    String bigqueryUri =
        "bq://YOUR_GOOGLE_CLOUD_PROJECT_ID.BIGQUERY_DATASET_ID.BIGQUERY_TABLE_OR_VIEW_ID";
    createDatasetTableBigquery(project, bigqueryDisplayName, bigqueryUri);
  }

  static void createDatasetTableBigquery(
      String project, String bigqueryDisplayName, String bigqueryUri)
      throws IOException, ExecutionException, InterruptedException, TimeoutException {
    DatasetServiceSettings settings =
        DatasetServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (DatasetServiceClient datasetServiceClient = DatasetServiceClient.create(settings)) {
      String location = "us-central1";
      String metadataSchemaUri =
          "gs://google-cloud-aiplatform/schema/dataset/metadata/tables_1.0.0.yaml";
      LocationName locationName = LocationName.of(project, location);

      String jsonString =
          "{\"input_config\": {\"bigquery_source\": {\"uri\": \"" + bigqueryUri + "\"}}}";
      Value.Builder metaData = Value.newBuilder();
      JsonFormat.parser().merge(jsonString, metaData);

      Dataset dataset =
          Dataset.newBuilder()
              .setDisplayName(bigqueryDisplayName)
              .setMetadataSchemaUri(metadataSchemaUri)
              .setMetadata(metaData)
              .build();

      OperationFuture<Dataset, CreateDatasetOperationMetadata> datasetFuture =
          datasetServiceClient.createDatasetAsync(locationName, dataset);
      System.out.format("Operation name: %s\n", datasetFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      Dataset datasetResponse = datasetFuture.get(300, TimeUnit.SECONDS);

      System.out.println("Create Dataset Table Bigquery sample");
      System.out.format("Name: %s\n", datasetResponse.getName());
      System.out.format("Display Name: %s\n", datasetResponse.getDisplayName());
      System.out.format("Metadata Schema Uri: %s\n", datasetResponse.getMetadataSchemaUri());
      System.out.format("Metadata: %s\n", datasetResponse.getMetadata());
    }
  }
}
```

### Node.js


在試用這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定操作說明進行設定。


詳情請參閱 [Agent Platform Node.js API 參考文件](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const datasetDisplayName = 'YOUR_DATASET_DISPLAY_NAME';
// const bigquerySourceUri = 'YOUR_BIGQUERY_SOURCE_URI';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Dataset Service Client library
const {DatasetServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const datasetServiceClient = new DatasetServiceClient(clientOptions);

async function createDatasetTabularBigquery() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const metadata = {
    structValue: {
      fields: {
        inputConfig: {
          structValue: {
            fields: {
              bigquerySource: {
                structValue: {
                  fields: {
                    uri: {
                      listValue: {
                        values: [{stringValue: bigquerySourceUri}],
                      },
                    },
                  },
                },
              },
            },
          },
        },
      },
    },
  };
  // Configure the dataset resource
  const dataset = {
    displayName: datasetDisplayName,
    metadataSchemaUri:
      'gs://google-cloud-aiplatform/schema/dataset/metadata/tabular_1.0.0.yaml',
    metadata: metadata,
  };
  const request = {
    parent,
    dataset,
  };

  // Create dataset request
  const [response] = await datasetServiceClient.createDataset(request);
  console.log(`Long running operation : ${response.name}`);

  // Wait for operation to complete
  await response.promise();
  const result = response.result;

  console.log('Create dataset tabular bigquery response');
  console.log(`\tName : ${result.name}`);
  console.log(`\tDisplay name : ${result.displayName}`);
  console.log(`\tMetadata schema uri : ${result.metadataSchemaUri}`);
  console.log(`\tMetadata : ${JSON.stringify(result.metadata)}`);
}
createDatasetTabularBigquery();
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def create_and_import_dataset_time_series_bigquery_sample(
        display_name: str,
        project: str,
        location: str,
        bigquery_source: str,
    ):

        aiplatform.init(project=project, location=location)

        dataset = aiplatform.TimeSeriesDataset.create(
            display_name=display_name,
            bigquery_source=bigquery_source,
        )

        dataset.wait()

        print(f'\tDataset: "{dataset.display_name}"')
        print(f'\tname: "{dataset.resource_name}"')

### 取得作業狀態


有些請求會啟動需要時間才能完成的長時間執行作業。這些請求會傳回作業名稱，您可以用它來查看作業狀態或取消作業。Agent Platform 提供了輔助方法，可用來呼叫長時間執行作業。詳情請參閱[使用長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations.md.txt)。

<br />

## 後續步驟

- [使用您的資料集訓練預測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt).
