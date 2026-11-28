---
title: "匯出 AutoML Edge 模型"
original_title: "Export Edge Model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-edge-model"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何使用 Gemini Enterprise Agent Platform，將您的圖片
AutoML Edge 模型匯出至 Cloud Storage。

如需瞭解如何匯出表格模型，請參閱
[匯出 AutoML 表格模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular.md.txt)。

## 簡介

在您[訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-console.md.txt) AutoML Edge
模型後，在某些情況下，您可以依您想要的使用方式，將模型匯出為不同
格式。匯出的模型檔案會儲存在
Cloud Storage 值區中，並可在您選擇的環境中
用於預測。

您無法在 Agent Platform 中使用 Edge 模型提供預測；
您必須將 Edge 模型部署至外部裝置，才能取得預測。

## 匯出模型

使用下列程式碼範例來識別 AutoML Edge 模型、
指定輸出檔案儲存位置，然後傳送匯出模型請求。

> [!NOTE]
> **注意：** `tflite-runtime` PyPI 套件已不再針對 Windows 與 macOS 維護。在這些平台上，您可以使用[完整的 TensorFlow 套件](https://www.tensorflow.org/install/)，或[從原始碼建構 `tflite-runtime` 套件](https://developers.google.com/edge/litert/build/cmake_pip)。

### 圖片

選取下方與您的目標對應的分頁：

### 分類

已訓練的 AutoML Edge 圖片分類模型可以下列
格式匯出：

- **TF Lite** - 將您的模型匯出為 TF Lite 套件，在邊緣或行動裝置上執行您的模型。
- **Edge TPU TF Lite** - 將您的模型匯出為 TF Lite 套件，在 Edge TPU 裝置上執行您的模型。
- **Container** - 將您的模型匯出為 TF Saved Model，在 Docker 容器上執行。
- **Core ML** - 匯出 .mlmodel 檔案，在 iOS 與 macOS 裝置上執行您的模型。
- **Tensorflow.js** - 將您的模型匯出為 TensorFlow.js 套件，在瀏覽器與 Node.js 中執行您的模型。

選取下方與您的語言或環境對應的分頁：

### Console

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往 **Models** 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 按一下要匯出的 AutoML Edge 模型的版本號，開啟其詳細資料頁面。
3. 按一下 **Export**。
4. 在 **Export model** 側邊視窗中，指定在 Cloud Storage 中儲存 Edge 模型匯出輸出的位置。
5. 按一下 **Export**。
6. 按一下 **Done**，關閉 **Export model** 側邊視窗。

### REST


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：您專案的位置。
- <var translate="no">PROJECT</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- <var translate="no">MODEL_ID</var>：您要匯出的已訓練 AutoML Edge 模型的 ID 號碼。
- <var translate="no">EXPORT_FORMAT</var>：您要匯出的 Edge 模型類型。對於這個目標，選項如下：
  - `tflite` (TF Lite) - 將您的模型匯出為 TF Lite 套件，在邊緣或行動裝置上執行您的模型。
  - `tf-saved-model` (Container) - 將您的模型匯出為 TF Saved Model，在 Docker 容器上執行。
  - `tf-js` (Tensorflow.js) - 將您的模型匯出為 TensorFlow.js 套件，在瀏覽器與 Node.js 中執行您的模型。
- <var translate="no">OUTPUT_BUCKET</var>：您要儲存 Edge 模型檔案的 Cloud Storage 值區目錄路徑。
- HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID:export
```
- 請求 JSON 主體：

```
{
  "outputConfig": {
    "exportFormatId": "EXPORT_FORMAT",
    "artifactDestination": {
      "outputUriPrefix": "gs://OUTPUT_BUCKET/"
    }
  }
}
```
- 若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動讓您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
- 回應包含規格相關資訊，以及 <var translate="no">OPERATION_ID</var>。

#### 回應

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.ExportModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-07-16T20:06:33.679353Z",
      "updateTime": "2020-07-16T20:06:33.679353Z"
    },
    "outputInfo": {
      "artifactOutputUri": "gs://OUTPUT_BUCKET/model-MODEL_ID/EXPORT_FORMAT/YYYY-MM-DDThh:mm:ss.sssZ"
    }
  }
}
```
- 您可以[取得匯出作業的狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-edge-model.md.txt#get-oper)，查看作業何時完成。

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

public class ExportModelSample {

  public static void main(String[] args)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String modelId = "YOUR_MODEL_ID";
    String gcsDestinationOutputUriPrefix = "gs://YOUR_GCS_SOURCE_BUCKET/path_to_your_destination/";
    String exportFormat = "YOUR_EXPORT_FORMAT";
    exportModelSample(project, modelId, gcsDestinationOutputUriPrefix, exportFormat);
  }

  static void exportModelSample(
      String project, String modelId, String gcsDestinationOutputUriPrefix, String exportFormat)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    ModelServiceSettings modelServiceSettings =
        ModelServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (ModelServiceClient modelServiceClient = ModelServiceClient.create(modelServiceSettings)) {
      String location = "us-central1";
      GcsDestination.Builder gcsDestination = GcsDestination.newBuilder();
      gcsDestination.setOutputUriPrefix(gcsDestinationOutputUriPrefix);

      ModelName modelName = ModelName.of(project, location, modelId);
      ExportModelRequest.OutputConfig outputConfig =
          ExportModelRequest.OutputConfig.newBuilder()
              .setExportFormatId(exportFormat)
              .setArtifactDestination(gcsDestination)
              .build();

      OperationFuture<ExportModelResponse, ExportModelOperationMetadata> exportModelResponseFuture =
          modelServiceClient.exportModelAsync(modelName, outputConfig);
      System.out.format(
          "Operation name: %s\n", exportModelResponseFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      ExportModelResponse exportModelResponse =
          exportModelResponseFuture.get(300, TimeUnit.SECONDS);

      System.out.format("Export Model Response: %s\n", exportModelResponse);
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
   (Not necessary if passing values as arguments)
 */

// const modelId = 'YOUR_MODEL_ID';
// const gcsDestinationOutputUriPrefix ='YOUR_GCS_DEST_OUTPUT_URI_PREFIX';
//    eg. "gs://<your-gcs-bucket>/destination_path"
// const exportFormat = 'YOUR_EXPORT_FORMAT';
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

async function exportModel() {
  // Configure the name resources
  const name = `projects/${project}/locations/${location}/models/${modelId}`;
  // Configure the outputConfig resources
  const outputConfig = {
    exportFormatId: exportFormat,
    gcsDestination: {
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
  const result = response.result;

  console.log(`Export model response : ${JSON.stringify(result)}`);
}
exportModel();
```


### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    from google.cloud import aiplatform


    def export_model_sample(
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
        client = aiplatform.gapic.ModelServiceClient(client_options=client_options)
        output_config = {
            "artifact_destination": {
                "output_uri_prefix": gcs_destination_output_uri_prefix
            },
            # For information about export formats: https://cloud.google.com/ai-platform-unified/docs/export/export-edge-model#aiplatform_export_model_sample-drest
            "export_format_id": "tf-saved-model",
        }
        name = client.model_path(project=project, location=location, model=model_id)
        response = client.export_model(name=name, output_config=output_config)
        print("Long running operation:", response.operation.name)
        print("output_info:", response.metadata.output_info)
        export_model_response = response.result(timeout=timeout)
        print("export_model_response:", export_model_response)

### 分類

已訓練的 AutoML Edge 圖片分類模型可以下列
格式匯出：

- **TF Lite** - 將您的模型匯出為 TF Lite 套件，在邊緣或行動裝置上執行您的模型。
- **Edge TPU TF Lite** - 將您的模型匯出為 TF Lite 套件，在 Edge TPU 裝置上執行您的模型。
- **Container** - 將您的模型匯出為 TF Saved Model，在 Docker 容器上執行。
- **Core ML** - 匯出 .mlmodel 檔案，在 iOS 與 macOS 裝置上執行您的模型。
- **Tensorflow.js** - 將您的模型匯出為 TensorFlow.js 套件，在瀏覽器與 Node.js 中執行您的模型。

選取下方與您的語言或環境對應的分頁：

### Console

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往 **Models** 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 按一下要匯出的 AutoML Edge 模型的版本號，開啟其詳細資料頁面。
3. 按一下 **Export**。
4. 在 **Export model** 側邊視窗中，指定在 Cloud Storage 中儲存 Edge 模型匯出輸出的位置。
5. 按一下 **Export**。
6. 按一下 **Done**，關閉 **Export model** 側邊視窗。

### REST


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：您專案的位置。
- <var translate="no">PROJECT</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- <var translate="no">MODEL_ID</var>：您要匯出的已訓練 AutoML Edge 模型的 ID 號碼。
- <var translate="no">EXPORT_FORMAT</var>：您要匯出的 Edge 模型類型。對於這個目標，選項如下：
  - `tflite` (TF Lite) - 將您的模型匯出為 TF Lite 套件，在邊緣或行動裝置上執行您的模型。
  - `tf-saved-model` (Container) - 將您的模型匯出為 TF Saved Model，在 Docker 容器上執行。
  - `tf-js` (Tensorflow.js) - 將您的模型匯出為 TensorFlow.js 套件，在瀏覽器與 Node.js 中執行您的模型。
- <var translate="no">OUTPUT_BUCKET</var>：您要儲存 Edge 模型檔案的 Cloud Storage 值區目錄路徑。
- HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID:export
```
- 請求 JSON 主體：

```
{
  "outputConfig": {
    "exportFormatId": "EXPORT_FORMAT",
    "artifactDestination": {
      "outputUriPrefix": "gs://OUTPUT_BUCKET/"
    }
  }
}
```
- 若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動讓您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
- 回應包含規格相關資訊，以及 <var translate="no">OPERATION_ID</var>。

#### 回應

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.ExportModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-07-16T20:06:33.679353Z",
      "updateTime": "2020-07-16T20:06:33.679353Z"
    },
    "outputInfo": {
      "artifactOutputUri": "gs://OUTPUT_BUCKET/model-MODEL_ID/EXPORT_FORMAT/YYYY-MM-DDThh:mm:ss.sssZ"
    }
  }
}
```
- 您可以[取得匯出作業的狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-edge-model.md.txt#get-oper)，查看作業何時完成。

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

public class ExportModelSample {

  public static void main(String[] args)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String modelId = "YOUR_MODEL_ID";
    String gcsDestinationOutputUriPrefix = "gs://YOUR_GCS_SOURCE_BUCKET/path_to_your_destination/";
    String exportFormat = "YOUR_EXPORT_FORMAT";
    exportModelSample(project, modelId, gcsDestinationOutputUriPrefix, exportFormat);
  }

  static void exportModelSample(
      String project, String modelId, String gcsDestinationOutputUriPrefix, String exportFormat)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    ModelServiceSettings modelServiceSettings =
        ModelServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (ModelServiceClient modelServiceClient = ModelServiceClient.create(modelServiceSettings)) {
      String location = "us-central1";
      GcsDestination.Builder gcsDestination = GcsDestination.newBuilder();
      gcsDestination.setOutputUriPrefix(gcsDestinationOutputUriPrefix);

      ModelName modelName = ModelName.of(project, location, modelId);
      ExportModelRequest.OutputConfig outputConfig =
          ExportModelRequest.OutputConfig.newBuilder()
              .setExportFormatId(exportFormat)
              .setArtifactDestination(gcsDestination)
              .build();

      OperationFuture<ExportModelResponse, ExportModelOperationMetadata> exportModelResponseFuture =
          modelServiceClient.exportModelAsync(modelName, outputConfig);
      System.out.format(
          "Operation name: %s\n", exportModelResponseFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      ExportModelResponse exportModelResponse =
          exportModelResponseFuture.get(300, TimeUnit.SECONDS);

      System.out.format("Export Model Response: %s\n", exportModelResponse);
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
   (Not necessary if passing values as arguments)
 */

// const modelId = 'YOUR_MODEL_ID';
// const gcsDestinationOutputUriPrefix ='YOUR_GCS_DEST_OUTPUT_URI_PREFIX';
//    eg. "gs://<your-gcs-bucket>/destination_path"
// const exportFormat = 'YOUR_EXPORT_FORMAT';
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

async function exportModel() {
  // Configure the name resources
  const name = `projects/${project}/locations/${location}/models/${modelId}`;
  // Configure the outputConfig resources
  const outputConfig = {
    exportFormatId: exportFormat,
    gcsDestination: {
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
  const result = response.result;

  console.log(`Export model response : ${JSON.stringify(result)}`);
}
exportModel();
```


### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    from google.cloud import aiplatform


    def export_model_sample(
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
        client = aiplatform.gapic.ModelServiceClient(client_options=client_options)
        output_config = {
            "artifact_destination": {
                "output_uri_prefix": gcs_destination_output_uri_prefix
            },
            # For information about export formats: https://cloud.google.com/ai-platform-unified/docs/export/export-edge-model#aiplatform_export_model_sample-drest
            "export_format_id": "tf-saved-model",
        }
        name = client.model_path(project=project, location=location, model=model_id)
        response = client.export_model(name=name, output_config=output_config)
        print("Long running operation:", response.operation.name)
        print("output_info:", response.metadata.output_info)
        export_model_response = response.result(timeout=timeout)
        print("export_model_response:", export_model_response)

### 物件偵測

> [!NOTE]
> **注意：** AutoML Edge 物件偵測處於維護模式。僅會處理嚴重故障。我們建議遷移至開放原始碼 (OSS) 模型等替代方案。

已訓練的 AutoML Edge 圖片物件偵測模型可以下列
格式匯出：

- **TF Lite** - 將您的模型匯出為 TF Lite 套件，在邊緣或行動裝置上執行您的模型。
- **Container** - 將您的模型匯出為 TF Saved Model，在 Docker 容器上執行。
- **Tensorflow.js** - 將您的模型匯出為 TensorFlow.js 套件，在瀏覽器與 Node.js 中執行您的模型。

選取下方與您的語言或環境對應的分頁：

### Console

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往 **Models** 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 按一下要匯出的 AutoML Edge 模型的版本號，開啟其詳細資料頁面。
3. 選取 **Deploy & Test** 分頁，查看可用的匯出格式。
4. 從 **Use your edge-optimized model** 區段中，選取您想要的匯出模型格式。
5. 在 **Export model** 側邊視窗中，指定在 Cloud Storage 中儲存 Edge 模型匯出輸出的位置。
6. 按一下 **Export**。
7. 按一下 **Done**，關閉 **Export model** 側邊視窗。

### REST


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：您專案的位置。
- <var translate="no">PROJECT</var>：.
- <var translate="no">MODEL_ID</var>：您要匯出的已訓練 AutoML Edge 模型的 ID 號碼。
- <var translate="no">EXPORT_FORMAT</var>：您要匯出的 Edge 模型類型。對於這個目標，選項如下：
  - `tflite` (TF Lite) - 將您的模型匯出為 TF Lite 套件，在邊緣或行動裝置上執行您的模型。
  - `tf-saved-model` (Container) - 將您的模型匯出為 TF Saved Model，在 Docker 容器上執行。
  - `tf-js` (Tensorflow.js) - 將您的模型匯出為 TensorFlow.js 套件，在瀏覽器與 Node.js 中執行您的模型。
- <var translate="no">OUTPUT_BUCKET</var>：您要儲存 Edge 模型檔案的 Cloud Storage 值區目錄路徑。
- HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID:export
```
- 請求 JSON 主體：

```
{
  "outputConfig": {
    "exportFormatId": "EXPORT_FORMAT",
    "artifactDestination": {
      "outputUriPrefix": "gs://OUTPUT_BUCKET/"
    }
  }
}
```
- 若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動讓您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
- 回應包含規格相關資訊，以及 <var translate="no">OPERATION_ID</var>。

#### 回應

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.ExportModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-07-16T20:06:33.679353Z",
      "updateTime": "2020-07-16T20:06:33.679353Z"
    },
    "outputInfo": {
      "artifactOutputUri": "gs://OUTPUT_BUCKET/model-MODEL_ID/EXPORT_FORMAT/YYYY-MM-DDThh:mm:ss.sssZ"
    }
  }
}
```
- 您可以[取得匯出作業的狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-edge-model.md.txt#get-oper)，查看作業何時完成。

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

public class ExportModelSample {

  public static void main(String[] args)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String modelId = "YOUR_MODEL_ID";
    String gcsDestinationOutputUriPrefix = "gs://YOUR_GCS_SOURCE_BUCKET/path_to_your_destination/";
    String exportFormat = "YOUR_EXPORT_FORMAT";
    exportModelSample(project, modelId, gcsDestinationOutputUriPrefix, exportFormat);
  }

  static void exportModelSample(
      String project, String modelId, String gcsDestinationOutputUriPrefix, String exportFormat)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    ModelServiceSettings modelServiceSettings =
        ModelServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (ModelServiceClient modelServiceClient = ModelServiceClient.create(modelServiceSettings)) {
      String location = "us-central1";
      GcsDestination.Builder gcsDestination = GcsDestination.newBuilder();
      gcsDestination.setOutputUriPrefix(gcsDestinationOutputUriPrefix);

      ModelName modelName = ModelName.of(project, location, modelId);
      ExportModelRequest.OutputConfig outputConfig =
          ExportModelRequest.OutputConfig.newBuilder()
              .setExportFormatId(exportFormat)
              .setArtifactDestination(gcsDestination)
              .build();

      OperationFuture<ExportModelResponse, ExportModelOperationMetadata> exportModelResponseFuture =
          modelServiceClient.exportModelAsync(modelName, outputConfig);
      System.out.format(
          "Operation name: %s\n", exportModelResponseFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      ExportModelResponse exportModelResponse =
          exportModelResponseFuture.get(300, TimeUnit.SECONDS);

      System.out.format("Export Model Response: %s\n", exportModelResponse);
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
   (Not necessary if passing values as arguments)
 */

// const modelId = 'YOUR_MODEL_ID';
// const gcsDestinationOutputUriPrefix ='YOUR_GCS_DEST_OUTPUT_URI_PREFIX';
//    eg. "gs://<your-gcs-bucket>/destination_path"
// const exportFormat = 'YOUR_EXPORT_FORMAT';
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

async function exportModel() {
  // Configure the name resources
  const name = `projects/${project}/locations/${location}/models/${modelId}`;
  // Configure the outputConfig resources
  const outputConfig = {
    exportFormatId: exportFormat,
    gcsDestination: {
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
  const result = response.result;

  console.log(`Export model response : ${JSON.stringify(result)}`);
}
exportModel();
```


### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    from google.cloud import aiplatform


    def export_model_sample(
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
        client = aiplatform.gapic.ModelServiceClient(client_options=client_options)
        output_config = {
            "artifact_destination": {
                "output_uri_prefix": gcs_destination_output_uri_prefix
            },
            # For information about export formats: https://cloud.google.com/ai-platform-unified/docs/export/export-edge-model#aiplatform_export_model_sample-drest
            "export_format_id": "tf-saved-model",
        }
        name = client.model_path(project=project, location=location, model=model_id)
        response = client.export_model(name=name, output_config=output_config)
        print("Long running operation:", response.operation.name)
        print("output_info:", response.metadata.output_info)
        export_model_response = response.result(timeout=timeout)
        print("export_model_response:", export_model_response)

## 取得作業狀態

### 圖片

使用下列程式碼取得匯出作業的狀態。這段
程式碼適用於所有目標：

### REST


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：您專案的位置。
- <var translate="no">PROJECT</var>：.
- <var translate="no">OPERATION_ID</var>：目標作業的 ID。這個 ID 通常包含在原始請求的回應中。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/operations/OPERATION_ID
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動讓您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/operations/OPERATION_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/operations/OPERATION_ID" | Select-Object -Expand Content
```
對於已完成的作業，您應該會看到類似以下的輸出：

```
{
  "name": "projects/PROJECT/locations/LOCATION/models/MODEL_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.ExportModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-10-12T20:53:40.130785Z",
      "updateTime": "2020-10-12T20:53:40.793983Z"
    },
    "outputInfo": {
      "artifactOutputUri": "gs://OUTPUT_BUCKET/model-MODEL_ID/EXPORT_FORMAT/YYYY-MM-DDThh:mm:ss.sssZ"
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.ExportModelResponse"
  }
}
```

## 輸出檔案

### 圖片

選取下方與您的模型格式對應的分頁：

### TF Lite

您在請求中指定的 `OUTPUT_BUCKET` 決定輸出
檔案的儲存位置。儲存輸出檔案的目錄格式如下：

- gs://<var translate="no">OUTPUT_BUCKET</var>/model-<var translate="no">MODEL_ID</var>/**tflite** /<var translate="no">YYYY-MM-DDThh:mm:ss.sssZ</var>/

**檔案：**

1. `model.tflite`：包含可供 TensorFlow Lite 使用的模型版本的檔案。

> [!IMPORTANT]
> **重點**：與 AutoML Vision 先前的匯出行為不同，在 Gemini Enterprise Agent Platform 中匯出這個格式，不會產生標籤檔案 (`dict.txt`) 作為輸出檔案之一。這項資訊現在包含在 `.tflite` 檔案本身。如需瞭解如何擷取這項資訊，請參閱下列 TensorFlow 文件：
>
> - [TensorFlow Lite inference with metadata](https://ai.google.dev/edge/litert/inference_with_metadata/overview)
> - [Generate model interfaces with TensorFlow Lite code generator](https://ai.google.dev/edge/litert/inference_with_metadata/codegen)
> - [Adding metadata to TensorFlow Lite models](https://ai.google.dev/edge/litert/models/metadata)

### Edge TPU

您在請求中指定的 `OUTPUT_BUCKET` 決定輸出
檔案的儲存位置。儲存輸出檔案的目錄格式如下：

- gs://<var translate="no">OUTPUT_BUCKET</var>/model-<var translate="no">MODEL_ID</var>/**edgetpu-tflite** /<var translate="no">YYYY-MM-DDThh:mm:ss.sssZ</var>/

**檔案：**

1. `edgetpu_model.tflite`：包含 TensorFlow Lite 模型版本的檔案，已通過 Edge TPU 編譯器處理，與 Edge TPU 相容。

> [!IMPORTANT]
> **重點**：與 AutoML Vision 先前的匯出行為不同，在 Gemini Enterprise Agent Platform 中匯出這個格式，不會產生標籤檔案 (`dict.txt`) 作為輸出檔案之一。這項資訊現在包含在 `.tflite` 檔案本身。如需瞭解如何擷取這項資訊，請參閱下列 TensorFlow 文件：
>
> - [TensorFlow Lite inference with metadata](https://ai.google.dev/edge/litert/inference_with_metadata/overview)
> - [Generate model interfaces with TensorFlow Lite code generator](https://ai.google.dev/edge/litert/inference_with_metadata/codegen)
> - [Adding metadata to TensorFlow Lite models](https://ai.google.dev/edge/litert/models/metadata)

### Container

您在請求中指定的 `OUTPUT_BUCKET` 決定輸出
檔案的儲存位置。儲存輸出檔案的目錄格式如下：

- gs://<var translate="no">OUTPUT_BUCKET</var>/model-<var translate="no">MODEL_ID</var>/**tf-saved-model** /<var translate="no">YYYY-MM-DDThh:mm:ss.sssZ</var>/

**檔案：**

1. `saved_model.pb`：protocol buffer 檔案，包含模型的圖形定義與權重。

### Core ML

您在請求中指定的 `OUTPUT_BUCKET` 決定輸出
檔案的儲存位置。儲存輸出檔案的目錄格式如下：

- gs://<var translate="no">OUTPUT_BUCKET</var>/model-<var translate="no">MODEL_ID</var>/**core-ml** /<var translate="no">YYYY-MM-DDThh:mm:ss.sssZ</var>/

**檔案：**

1. `dict.txt`：標籤檔案。標籤檔案 `dict.txt` 中的每一行都代表模型傳回的預測的一個標籤，順序與提出請求時相同。


   **`dict.txt` 範例**

   ```
   roses
   daisy
   tulips
   dandelion
   sunflowers
   ```
2. `model.mlmodel`：指定 Core ML 模型的檔案。

### Tensorflow.js

您在請求中指定的 `OUTPUT_BUCKET` 決定輸出
檔案的儲存位置。儲存輸出檔案的目錄格式如下：

- gs://<var translate="no">OUTPUT_BUCKET</var>/model-<var translate="no">MODEL_ID</var>/**tf-js** /<var translate="no">YYYY-MM-DDThh:mm:ss.sssZ</var>/

**檔案：**

1. `dict.txt`：標籤檔案。標籤檔案 `dict.txt` 中的每一行都代表模型傳回的預測的一個標籤，順序與提出請求時相同。


   **`dict.txt` 範例**

   ```
   roses
   daisy
   tulips
   dandelion
   sunflowers
   ```
2. `group1-shard1of3.bin`：二進位檔案。
3. `group1-shard2of3.bin`：二進位檔案。
4. `group1-shard3of3.bin`：二進位檔案。
5. `model.json`：模型的 JSON 檔案表示法。


   **範例** `model.json`（為求清晰已縮短）

   ```
   {
     "format": "graph-model",
     "generatedBy": "2.4.0",
     "convertedBy": "TensorFlow.js Converter v1.7.0",
     "userDefinedMetadata": {
       "signature": {
         "inputs": {
           "image:0": {
             "name": "image:0",
             "dtype": "DT_FLOAT",
             "tensorShape": {
               "dim": [
                 {
                   "size": "1"
                 },
                 {
                   "size": "224"
                 },
                 {
                   "size": "224"
                 },
                 {
                   "size": "3"
                 }
               ]
             }
           }
         },
         "outputs": {
           "scores:0": {
             "name": "scores:0",
             "dtype": "DT_FLOAT",
             "tensorShape": {
               "dim": [
                 {
                   "size": "1"
                 },
                 {
                   "size": "5"
                 }
               ]
             }
           }
         }
       }
     },
     "modelTopology": {
       "node": [
         {
           "name": "image",
           "op": "Placeholder",
           "attr": {
             "dtype": {
               "type": "DT_FLOAT"
             },
             "shape": {
               "shape": {
                 "dim": [
                   {
                     "size": "1"
                   },
                   {
                     "size": "224"
                   },
                   {
                     "size": "224"
                   },
                   {
                     "size": "3"
                   }
                 ]
               }
             }
           }
         },
         {
           "name": "mnas_v4_a_1/feature_network/feature_extractor/Mean/reduction_indices",
           "op": "Const",
           "attr": {
             "value": {
               "tensor": {
                 "dtype": "DT_INT32",
                 "tensorShape": {
                   "dim": [
                     {
                       "size": "2"
                     }
                   ]
                 }
               }
             },
             "dtype": {
               "type": "DT_INT32"
             }
           }
         },
         ...
         {
           "name": "scores",
           "op": "Identity",
           "input": [
             "Softmax"
           ],
           "attr": {
             "T": {
               "type": "DT_FLOAT"
             }
           }
         }
       ],
       "library": {},
       "versions": {}
     },
     "weightsManifest": [
       {
         "paths": [
           "group1-shard1of3.bin",
           "group1-shard2of3.bin",
           "group1-shard3of3.bin"
         ],
         "weights": [
           {
             "name": "mnas_v4_a_1/feature_network/feature_extractor/Mean/reduction_indices",
             "shape": [
               2
             ],
             "dtype": "int32"
           },
           {
             "name": "mnas_v4_a/output/fc/tf_layer/kernel",
             "shape": [
               1280,
               5
             ],
             "dtype": "float32"
           },
           ...
           {
             "name": "mnas_v4_a_1/feature_network/lead_cell_17/op_0/conv2d_0/Conv2D_weights",
             "shape": [
               1,
               1,
               320,
               1280
             ],
             "dtype": "float32"
           },
           {
             "name": "mnas_v4_a_1/feature_network/cell_14/op_0/expand_0/Conv2D_bn_offset",
             "shape": [
               1152
             ],
             "dtype": "float32"
           }
         ]
       }
     ]
   }
   ```
