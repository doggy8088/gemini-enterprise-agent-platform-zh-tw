---
title: "匯出 AutoML 表格模型"
original_title: "Export Model Tabular"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁說明如何使用 Gemini Enterprise Agent Platform，將 AutoML 表格模型匯出至 Cloud Storage、將模型下載至地端伺服器或由其他雲端服務供應商代管的伺服器，然後使用 Docker 讓模型可供預測使用。

如需瞭解如何匯出圖片與影片 Edge 模型，請參閱
[匯出 AutoML Edge 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-edge-model.md.txt)。

在匯出表格模型後，如要將模型匯回
Agent Platform，請參閱
[將模型匯入 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)。

## 限制

匯出 AutoML 表格模型有下列限制：

- 您只能匯出 AutoML 表格分類與迴歸
  模型。系統不支援匯出 AutoML 表格預測模型。

- 已匯出的表格模型無法使用 Vertex Explainable AI。如需
  使用 Vertex Explainable AI，您必須從 Agent Platform 代管的模型提供預測。

- 匯出的表格模型只能在支援
  Advanced Vector Extensions (AVX) 指令集的 x86 架構 CPU 上執行。

## 匯出程序

匯出模型的步驟如下：

1. [設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular.md.txt#before-you-begin)。
2. [匯出模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular.md.txt#export)。
3. [拉取並執行模型伺服器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular.md.txt#pull-and-run-server)。
4. [請求預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular.md.txt#get-predictions)。

## 事前準備

在完成這項工作之前，您必須先完成下列工作：

- 按照 [設定專案與開發環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment.md.txt) 的說明設定您的專案。
- [訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt#automl)您要下載的模型。
- 在用來執行匯出模型的伺服器上，安裝並初始化 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs.md.txt)。
- 在您的伺服器上安裝 [Docker](https://hub.docker.com/search/?type=edition&offering=community)。

## 匯出模型

### Console

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往
   **Models** 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 按一下要匯出的表格模型，開啟其詳細資料頁面。

3. 按一下按鈕列中的 **Export**，匯出您的模型。

4. 在所選位置中選取或建立 Cloud Storage 資料夾。

   值區必須符合[值區需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#buckets)。

   您無法將模型匯出至頂層值區。您至少必須
   使用一層資料夾。

   為獲得最佳結果，請建立新的空白資料夾。您將在後續步驟中複製該資料夾的
   全部內容。
5. 按一下 **Export**。

   您將在下一節把匯出的模型下載至您的伺服器。

### REST

您可以使用 [models.export](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/export.md.txt) 方法，將模型匯出至 Cloud Storage。

<br />


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：您的區域。
- <var translate="no">PROJECT</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)
- <var translate="no">MODEL_ID</var>：您要匯出的模型 ID。
- <var translate="no">GCS_DESTINATION</var> ：您在 Cloud Storage 中的目的地資料夾。例如 `gs://export-bucket/exports`。


  您無法將模型匯出至頂層值區。您至少必須
  使用一層資料夾。


  該資料夾必須符合
  [值區需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#buckets)。


  為獲得最佳結果，請建立新的資料夾。您將在後續步驟中複製該資料夾的全部內容。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID:export
```


請求 JSON 主體：

```
{
  "outputConfig": {
    "exportFormatId": "tf-saved-model",
    "artifactDestination": {
      "outputUriPrefix": "GCS_DESTINATION"
    }
  }
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID:export"
```


#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID:export" | Select-Object -Expand Content
```


您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/models/MODEL_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.ExportModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-10-12T20:53:40.130785Z",
      "updateTime": "2020-10-12T20:53:40.130785Z"
    },
    "outputInfo": {
      "artifactOutputUri": "gs://OUTPUT_BUCKET/model-MODEL_ID/EXPORT_FORMAT/YYYY-MM-DDThh:mm:ss.sssZ"
    }
  }
}
```

### Java

在試用這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定說明操作。


如需更多資訊，請參閱
[Agent Platform Java API
參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.api.gax.longrunning.OperationFuture;
import com.google.cloud.aiplatform.v1.ExportModelOperationMetadata;
import com.google.cloud.aiplatform.v1.ExportModelRequest;
import com.google.cloud.aiplatform.v1.ExportModelResponse;
import com.google.cloud.aiplatform.v1.GcsDestination;
import com.google.cloud.aiplatform.v1.ModelName;
import com.google.cloud.aiplatform.v1.ModelServiceClient;
import com.google.cloud.aiplatform.v1.ModelServiceSettings;
import java.io.IOException;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class ExportModelTabularClassificationSample {
  public static void main(String[] args)
      throws InterruptedException, ExecutionException, TimeoutException, IOException {
    // TODO(developer): Replace these variables before running the sample.
    String gcsDestinationOutputUriPrefix = "gs://your-gcs-bucket/destination_path";
    String project = "YOUR_PROJECT_ID";
    String modelId = "YOUR_MODEL_ID";
    exportModelTableClassification(gcsDestinationOutputUriPrefix, project, modelId);
  }

  static void exportModelTableClassification(
      String gcsDestinationOutputUriPrefix, String project, String modelId)
      throws IOException, ExecutionException, InterruptedException, TimeoutException {
    ModelServiceSettings modelServiceSettings =
        ModelServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (ModelServiceClient modelServiceClient = ModelServiceClient.create(modelServiceSettings)) {
      String location = "us-central1";
      ModelName modelName = ModelName.of(project, location, modelId);

      GcsDestination.Builder gcsDestination = GcsDestination.newBuilder();
      gcsDestination.setOutputUriPrefix(gcsDestinationOutputUriPrefix);
      ExportModelRequest.OutputConfig outputConfig =
          ExportModelRequest.OutputConfig.newBuilder()
              .setExportFormatId("tf-saved-model")
              .setArtifactDestination(gcsDestination)
              .build();

      OperationFuture<ExportModelResponse, ExportModelOperationMetadata> exportModelResponseFuture =
          modelServiceClient.exportModelAsync(modelName, outputConfig);
      System.out.format(
          "Operation name: %s\n", exportModelResponseFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      ExportModelResponse exportModelResponse =
          exportModelResponseFuture.get(300, TimeUnit.SECONDS);
      System.out.format(
          "Export Model Tabular Classification Response: %s", exportModelResponse.toString());
    }
  }
}
```

### Node.js

在試用這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定說明操作。


如需更多資訊，請參閱
[Agent Platform Node.js API
參考文件](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const gcsDestinationOutputUriPrefix ='YOUR_GCS_DESTINATION_\
// OUTPUT_URI_PREFIX'; eg. "gs://<your-gcs-bucket>/destination_path"
// const modelId = 'YOUR_MODEL_ID';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Model Service Client library
const {ModelServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const modelServiceClient = new ModelServiceClient(clientOptions);

async function exportModelTabularClassification() {
  // Configure the name resources
  const name = `projects/${project}/locations/${location}/models/${modelId}`;
  // Configure the outputConfig resources
  const outputConfig = {
    exportFormatId: 'tf-saved-model',
    artifactDestination: {
      outputUriPrefix: gcsDestinationOutputUriPrefix,
    },
  };
  const request = {
    name,
    outputConfig,
  };

  // Export Model request
  const [response] = await modelServiceClient.exportModel(request);
  console.log(`Long running operation : ${response.name}`);

  // Wait for operation to complete
  await response.promise();
  console.log(`Export model response : ${JSON.stringify(response.result)}`);
}
exportModelTabularClassification();
```


### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    from google.cloud import aiplatform_v1beta1


    def export_model_tabular_classification_sample(
        project: str,
        model_id: str,
        gcs_destination_output_uri_prefix: str,
        location: str = "us-central1",
        api_endpoint: str = "us-central1-aiplatform.googleapis.com",
        timeout: int = 300,
    ):
        # The AI Platform services require regional API endpoints.
        client_options = {"api_endpoint": api_endpoint}
        # Initialize client that will be used to create and send requests.
        # This client only needs to be created once, and can be reused for multiple requests.
        client = aiplatform_v1beta1.ModelServiceClient(client_options=client_options)
        gcs_destination = {"output_uri_prefix": gcs_destination_output_uri_prefix}
        output_config = {
            "artifact_destination": gcs_destination,
            "export_format_id": "tf-saved-model",
        }
        name = client.model_path(project=project, location=location, model=model_id)
        response = client.export_model(name=name, output_config=output_config)
        print("Long running operation:", response.operation.name)
        print("output_info:", response.metadata.output_info)
        export_model_response = response.result(timeout=timeout)
        print("export_model_response:", export_model_response)

<br />

### 取得匯出作業的狀態


有些請求會啟動需要時間才能完成的長時間執行作業。這些
請求會傳回作業名稱，您可以用來查看作業的
狀態或取消作業。Agent Platform 提供輔助方法，
讓您能對長時間執行作業進行呼叫。如需更多資訊，請參閱 [使用長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations.md.txt)。

<br />

## 拉取並執行模型伺服器

在這項工作中，您將從 Cloud Storage 下載匯出的模型，
並啟動 Docker 容器，讓您的模型準備好接收預測
請求。

如要拉取並執行模型伺服器：

1. 在要執行模型的機器上，切換至您要
   儲存匯出模型的目錄。

2. 下載匯出的模型：

       gcloudstorage cp <var>gcs-destination</var> . --recursive

   其中 <var translate="no">gcs-destination</var> 是匯出模型在 Cloud Storage 中的
   位置路徑。

   模型會複製到您目前的目錄，路徑如下：

   `./model-<model-id>/tf-saved-model/<export-timestamp>`

   路徑中可能包含 `tf-saved-model` 或 `custom-trained`。
3. 重新命名目錄，移除時間戳記。

       mv model-<model-id>/tf-saved-model/<export-timestamp> model-<model-id>/tf-saved-model/<new-dir-name>

   時間戳記會使目錄對 Docker 而言無效。
4. 拉取模型伺服器 Docker 映像檔。

       sudo docker pull MODEL_SERVER_IMAGE

   要拉取的模型伺服器映像檔位於匯出模型目錄中的 `environment.json` 檔案。
   其路徑應如下：

   `./model-<model-id>/tf-saved-model/<new-dir-name>/environment.json`
5. 使用您剛建立的目錄名稱啟動 Docker 容器：

       docker run -v `pwd`/model-<model-id>/tf-saved-model/<new-dir-name>:/models/default -p 8080:8080 -it MODEL_SERVER_IMAGE

您可以隨時使用 `Ctrl-C` 停止模型伺服器。

### 更新模型伺服器 Docker 容器

由於您在匯出模型時下載了模型伺服器 Docker 容器，
因此您必須明確更新模型伺服器，才能取得
更新與錯誤修正。您應定期使用下列指令更新模型伺服器：

```bash
docker pull MODEL_SERVER_IMAGE
```


請確認 Docker 映像檔 URI 與您先前拉取的 Docker 映像檔
URI 相符。

## 從匯出的模型取得預測

Agent Platform 映像檔容器中的模型伺服器會處理
預測請求並傳回預測結果。

已匯出的模型不支援批次預測。

### 預測資料格式

您以下列 JSON 格式提供預測請求的資料（`payload` 欄位）：

```
{ "instances": [ { "column_name_1": value, "column_name_2": value, … } , … ] }
```


> [!NOTE]
> **注意：** 已匯出的 Agent Platform 模型不會驗證預測請求的資料格式。也就是說，格式大致正確但缺少欄位、欄位名稱有誤、甚至是針對完全不同模型的預測請求，都會傳回（有瑕疵或可能毫無意義的）預測結果。請務必確認您傳送至匯出模型的預測請求正確無誤。

下列範例顯示含有三個欄位的請求：一個類別欄位、
一個數字陣列，以及一個 struct。這個請求包含兩個資料列。

```
{
  "instances": [
    {
      "categorical_col": "mouse",
      "num_array_col": [
        1,
        2,
        3
      ],
      "struct_col": {
        "foo": "piano",
        "bar": "2019-05-17T23:56:09.05Z"
      }
    },
    {
      "categorical_col": "dog",
      "num_array_col": [
        5,
        6,
        7
      ],
      "struct_col": {
        "foo": "guitar",
        "bar": "2019-06-17T23:56:09.05Z"
      }
    }
  ]
}
```


### 發出預測請求

1. 將您的請求資料放入文字檔案，例如 `tmp/request.json`。

   預測請求中的資料列數稱為 *mini-batch
   size*，會影響預測的延遲與輸送量。mini-
   batch size 越大，延遲與輸送量越高。如要降低延遲，請使用
   較小的 mini-batch size。如要提高輸送量，請增加 mini-batch
   size。最常用的 mini-batch size 為 1、32、64、128、256、512
   與 1024。
2. 請求預測：

       curl -X POST --data @/tmp/request.json http://localhost:8080/predict

### 預測結果格式

結果的格式取決於您的模型目標。

#### 分類模型結果

分類模型（二元與多類別）的預測結果會針對目標欄位的每個可能值傳回
機率分數。您必須自行決定如何使用這些分數。例如，如要從提供的分數得到二元
分類結果，您需要找出一個門檻值。
如果有兩個類別「A」與「B」，當「A」的分數大於所選門檻值時，您應將該範例分類為「A」，
否則分類為「B」。
對於不平衡的資料集，門檻值可能接近 100% 或 0%。

分類模型的結果酬載類似下列範例：

```
{
  "predictions": [
    {
      "scores": [
        0.539999994635582,
        0.2599999845027924,
        0.2000000208627896
      ],
      "classes": [
        "apple",
        "orange",
        "grape"
      ]
    },
    {
      "scores": [
        0.23999999463558197,
        0.35999998450279236,
        0.40000002086278963
      ],
      "classes": [
        "apple",
        "orange",
        "grape"
      ]
    }
  ]
}
```


#### 迴歸模型結果

系統會為預測請求的每個有效資料列傳回一個預測值。
已匯出的模型不會傳回預測區間。

迴歸模型的結果酬載類似下列範例：

```
{
  "predictions": [
    {
      "value": -304.3663330078125,
      "lower_bound": -56.32196807861328,
      "upper_bound": 126.51904296875
    },
    {
      "value": -112.3663330078125,
      "lower_bound": 16.32196807861328,
      "upper_bound": 255.51904296875
    }
  ]
}
```


## 後續步驟

- 瞭解如何[將匯出的表格模型匯回 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)。
