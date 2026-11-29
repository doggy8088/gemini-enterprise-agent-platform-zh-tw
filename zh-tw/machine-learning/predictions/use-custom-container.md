---
title: "使用自訂容器"
original_title: "Use custom container"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container"
lastmod: "2026-11-20T00:25:24+00:00"
---

如要自訂 Agent Platform 為您自訂訓練的模型提供線上推論的方式，您可以在建立 [`Model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) 資源時，指定自訂容器，而非 [預先建置的容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers)。使用自訂容器時，Agent Platform 會在每個推論節點上執行您選擇的 Docker 容器。

您可能會因為下列任何原因而想使用自訂容器：

- 從使用 [預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt) 無法提供的架構訓練的 ML 模型提供推論
- 預處理推論請求，或後處理模型產生的推論
- 執行以您選擇的程式語言撰寫的推論伺服器
- 安裝您想用來客製化推論的相依元件

本指南說明如何建立使用自訂容器的模型。本指南不提供設計與建立 Docker 容器映像檔的詳細說明。

## 準備容器映像檔

如要建立使用自訂容器的 `Model`，您必須提供 Docker 容器映像檔作為該容器的基礎。此容器映像檔必須符合 [自訂容器需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements) 中所述的需求。

如果您打算使用由您信任的第三方建立的現有容器映像檔，或許可以略過以下一或兩個小節。

### 建立容器映像檔

設計並建置符合 [容器映像檔需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#image) 的 Docker 容器映像檔。

如要了解設計與建置 Docker 容器映像檔的基礎知識，請閱讀 [Docker 文件快速入門](https://docs.docker.com/get-started/)

### 將容器映像檔推送至 Artifact Registry

將您的容器映像檔推送至 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt) 存放區。

了解如何 [將容器映像檔推送至 Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling)。

## 建立 `Model`

如要建立使用自訂容器的 `Model`，請執行下列其中一項操作：

- [匯入自訂訓練的模型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)

- [建立執行 `CustomJob` 並將產生的成品匯入為 `Model` 的 `TrainingPipeline`。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline#custom-job-model-upload)

以下各節說明在以其中一種方式建立 `Model` 時，如何設定與自訂容器相關的 API 欄位。

### 與容器相關的 API 欄位

建立 `Model` 時，請務必設定 [`containerSpec` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.container_spec)，填入您的自訂容器詳細資料，而非 [預先建置的容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers)。

您必須在 `Model.containerSpec` 欄位中指定 [`ModelContainerSpec` 訊息](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#modelcontainerspec)。在此訊息中，您可以指定下列子欄位：

`imageUri`（必填）

:   您容器映像檔的 Artifact Registry URI。指定摘要（`IMAGE@sha256:DIGEST`）、標籤（`IMAGE:TAG`），或兩者皆不指定（預設為 `:latest`）；請勿在同一個 URI 中同時指定標籤與摘要。詳情請參閱 [映像檔 URI 格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#image-uri-format)。

    如果您使用 [`gcloud ai models upload` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload)，可以使用 `--container-image-uri` 旗標指定此欄位。

`command`（選用）

:   由可執行檔與引數組成的陣列，用於覆寫容器的 [`ENTRYPOINT` 指示](https://docs.docker.com/engine/reference/builder/#entrypoint)。如要進一步了解如何設定此欄位的格式，以及它與 `args` 欄位的互動方式，請閱讀 [`ModelContainerSpec` 的 API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#modelcontainerspec)。

    如果您使用 `gcloud ai models upload` 指令，可以使用 `--container-command` 旗標指定此欄位。

`args`（選用）

:   由可執行檔與引數組成的陣列，用於覆寫容器的 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd)
    如要進一步了解如何設定此欄位的格式，以及它與 `command` 欄位的互動方式，請閱讀 [`ModelContainerSpec` 的 API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#modelcontainerspec)。

    如果您使用 `gcloud ai models upload` 指令，可以使用 `--container-args` 旗標指定此欄位。

`ports`（選用）

:   連接埠陣列；Agent Platform 會將 [存活檢查、健康狀態檢查與推論請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#image) 傳送至您容器上列出的第一個連接埠，或預設的 `8080`。指定其他連接埠不會產生任何作用。

    如果您使用 `gcloud ai models upload` 指令，可以使用 `--container-ports` 旗標指定此欄位。

`env`（選用）

:   環境變數陣列，容器的 `ENTRYPOINT` 指示，以及 `command` 與 `args` 欄位都可以參照這些變數。如要進一步了解其他欄位如何參照這些環境變數，請閱讀 [`ModelContainerSpec` 的 API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#modelcontainerspec)。

    如果您使用 `gcloud ai models upload` 指令，可以使用 `--container-env-vars` 旗標指定此欄位。

`healthRoute`（選用）

:   您希望 Agent Platform 傳送 [健康狀態檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#health) 的容器 HTTP 伺服器路徑。

    如果您未指定此欄位，當您將 `Model` 以 `DeployedModel` 的形式部署至 `Endpoint` 資源時，預設路徑為 `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL`，其中 <var translate="no">ENDPOINT</var> 會替換為 `Endpoint` 的 [`name` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#Endpoint.FIELDS.name) 最後一個區段（`endpoints/` 之後的部分），而 <var translate="no">DEPLOYED_MODEL</var> 會替換為 `DeployedModel` 的 [`id` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#DeployedModel.FIELDS.id)。

    如果您使用 `gcloud ai models upload` 指令，可以使用 `--container-health-route` 旗標指定此欄位。

`predictRoute`（選用）

:   您希望 Agent Platform 轉送 [推論請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#inference) 的容器 HTTP 伺服器路徑。

    如果您未指定此欄位，當您將 `Model` 以 `DeployedModel` 的形式部署至 `Endpoint` 資源時，預設路徑為 `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict`，其中 <var translate="no">ENDPOINT</var> 會替換為 `Endpoint` 的 [`name` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#Endpoint.FIELDS.name) 最後一個區段（`endpoints/` 之後的部分），而 <var translate="no">DEPLOYED_MODEL</var> 會替換為 `DeployedModel` 的 [`id` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#DeployedModel.FIELDS.id)。

    如果您使用 `gcloud ai models upload` 指令，可以使用 `--container-predict-route` 旗標指定此欄位。

`invokeRoutePrefix`（選用）

:   自訂容器的 invoke 路徑前置詞。將此欄位設為 "/\*" 可為模型啟用任意路由。部署後，模型伺服器上的任何非根路徑都可以透過 invoke HTTP 呼叫存取，例如，"/invoke/foo/bar" 會轉送為 "/foo/bar" 給模型伺服器。此功能處於公開預覽階段。如要建立已啟用 invoke 的模型，請依照 [使用任意自訂路徑](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-arbitrary-custom-routes.md.txt) 的操作說明進行。

`sharedMemorySizeMb`（選用）

:   以 MB 為單位，為模型保留在共用記憶體磁碟區中的 VM 記憶體數量。

    共用記憶體是一種處理程序間通訊 (IPC) 機制，可讓多個處理程序存取並操作共同的記憶體區塊。所需的共用記憶體數量（如果有的話）是容器與模型的實作細節。請參閱模型伺服器文件以取得相關指引。

    如果您使用 `gcloud ai models upload` 指令，可以使用 `--container-shared-memory-size-mb` 旗標指定此欄位。

`startupProbe`（選用）

:   用於檢查容器應用程式是否已啟動的探查規格。

    如果您使用 `gcloud ai models upload` 指令，可以使用 `--container-startup-probe-exec, --container-startup-probe-period-seconds, --container-startup-probe-timeout-seconds` 旗標指定此欄位。

`healthProbe`（選用）

:   用於檢查容器是否已就緒可以接受流量的探查規格。

    如果您使用 `gcloud ai models upload` 指令，可以使用 `--container-health-probe-exec, --container-health-probe-period-seconds, --container-health-probe-timeout-seconds` 旗標指定此欄位。

除了您在 `Model.containerSpec.env` 欄位中設定的變數之外，Agent Platform 還會根據您的設定設定其他幾個變數。進一步了解 [在這些欄位與容器的 `ENTRYPOINT` 指示中使用這些環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#variables)。

### 模型匯入範例

以下範例說明匯入模型時，如何指定與容器相關的 API 欄位。

> [!NOTE]
> **注意：**如果您使用 `TrainingPipeline` 建立 `Model`，必須在不同的情境中指定這些欄位。您無法使用 Google Cloud CLI 建立 `TrainingPipeline`。[進一步了解如何建立自訂 `TrainingPipeline` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)。

### gcloud

以下範例使用 [`gcloud ai models upload` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload)：

```bash
gcloud ai models upload \
  --region=LOCATION \
  --display-name=MODEL_NAME \
  --container-image-uri=IMAGE_URI \\
--container-command=COMMAND \\
--container-args=ARGS \\
--container-ports=PORTS \\
--container-env-vars=ENV \\
--container-health-route=HEALTH_ROUTE \\
--container-predict-route=PREDICT_ROUTE \\
--container-shared-memory-size-mb=SHARED_MEMORY_SIZE \\
--container-startup-probe-exec=STARTUP_PROBE_EXEC \\
--container-startup-probe-period-seconds=STARTUP_PROBE_PERIOD \\
--container-startup-probe-timeout-seconds=STARTUP_PROBE_TIMEOUT \\
--container-health-probe-exec=HEALTH_PROBE_EXEC \\
--container-health-probe-period-seconds=HEALTH_PROBE_PERIOD \\
--container-health-probe-timeout-seconds=HEALTH_PROBE_TIMEOUT \
  --artifact-uri=PATH_TO_MODEL_ARTIFACT_DIRECTORY
```

`--container-image-uri` 旗標為必填；所有其他以 `--container-` 開頭的旗標皆為選用。如要了解這些欄位的取值，請參閱 [本指南的前一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt#fields)。

### Java


嘗試此範例前，請依照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定操作說明進行。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.api.gax.longrunning.OperationFuture;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.Model;
import com.google.cloud.aiplatform.v1.ModelContainerSpec;
import com.google.cloud.aiplatform.v1.ModelServiceClient;
import com.google.cloud.aiplatform.v1.ModelServiceSettings;
import com.google.cloud.aiplatform.v1.UploadModelOperationMetadata;
import com.google.cloud.aiplatform.v1.UploadModelResponse;
import java.io.IOException;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class UploadModelSample {
  public static void main(String[] args)
      throws InterruptedException, ExecutionException, TimeoutException, IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String modelDisplayName = "YOUR_MODEL_DISPLAY_NAME";
    String metadataSchemaUri =
        "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml";
    String imageUri = "YOUR_IMAGE_URI";
    String artifactUri = "gs://your-gcs-bucket/artifact_path";
    uploadModel(project, modelDisplayName, metadataSchemaUri, imageUri, artifactUri);
  }

  static void uploadModel(
      String project,
      String modelDisplayName,
      String metadataSchemaUri,
      String imageUri,
      String artifactUri)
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
      LocationName locationName = LocationName.of(project, location);

[ModelContainerSpec](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.ModelContainerSpec.html) modelContainerSpec =
[ModelContainerSpec](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.ModelContainerSpec.html).newBuilder().setImageUri(imageUri).build();

      Model model =
          Model.newBuilder()
              .setDisplayName(modelDisplayName)
              .setMetadataSchemaUri(metadataSchemaUri)
              .setArtifactUri(artifactUri)
              .setContainerSpec(modelContainerSpec)
              .build();

      OperationFuture<UploadModelResponse, UploadModelOperationMetadata> uploadModelResponseFuture =
          modelServiceClient.uploadModelAsync(locationName, model);
      System.out.format(
          "Operation name: %s\n", uploadModelResponseFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      UploadModelResponse uploadModelResponse = uploadModelResponseFuture.get(5, TimeUnit.MINUTES);

      System.out.println("Upload Model Response");
      System.out.format("Model: %s\n", uploadModelResponse.getModel());
    }
  }
}
```

### Node.js


嘗試此範例前，請依照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定操作說明進行。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 */

// const modelDisplayName = 'YOUR_MODEL_DISPLAY_NAME';
// const metadataSchemaUri = 'YOUR_METADATA_SCHEMA_URI';
// const imageUri = 'YOUR_IMAGE_URI';
// const artifactUri = 'YOUR_ARTIFACT_URI';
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

async function uploadModel() {
  // Configure the parent resources
  const parent = `projects/${project}/locations/${location}`;
  // Configure the model resources
  const model = {
    displayName: modelDisplayName,
    metadataSchemaUri: '',
    artifactUri: artifactUri,
containerSpec: {
imageUri: imageUri,
command: \[\],
args: \[\],
env: \[\],
ports: \[\],
predictRoute: '',
healthRoute: '',
},
  };
  const request = {
    parent,
    model,
  };

  console.log('PARENT AND MODEL');
  console.log(parent, model);
  // Upload Model request
  const [response] = await modelServiceClient.uploadModel(request);
  console.log(`Long running operation : ${response.name}`);

  // Wait for operation to complete
  await response.promise();
  const result = response.result;

  console.log('Upload model response ');
  console.log(`\tModel : ${result.model}`);
}
uploadModel();
```

### Python

如要了解如何安裝或更新 Vertex AI SDK for Python，請參閱 [安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    from typing import Dict, Optional, Sequence

    from google.cloud import aiplatform
    from google.cloud.aiplatform import explain


    def upload_model_sample(
        project: str,
        location: str,
        display_name: str,
        serving_container_image_uri: str,
        artifact_uri: Optional[str] = None,
        serving_container_predict_route: Optional[str] = None,
        serving_container_health_route: Optional[str] = None,
        description: Optional[str] = None,
        serving_container_command: Optional[Sequence[str]] = None,
        serving_container_args: Optional[Sequence[str]] = None,
        serving_container_environment_variables: Optional[Dict[str, str]] = None,
        serving_container_ports: Optional[Sequence[int]] = None,
        instance_schema_uri: Optional[str] = None,
        parameters_schema_uri: Optional[str] = None,
        prediction_schema_uri: Optional[str] = None,
        explanation_metadata: Optional[explain.ExplanationMetadata] = None,
        explanation_parameters: Optional[explain.ExplanationParameters] = None,
        sync: bool = True,
    ):

    aiplatform.init(project=project, location=location)

        model = aiplatform.Model.upload(
            display_name=display_name,
            artifact_uri=artifact_uri,
            serving_container_image_uri=serving_container_image_uri,
    serving_container_predict_route=serving_container_predict_route,
    serving_container_health_route=serving_container_health_route,
    instance_schema_uri=instance_schema_uri,
    parameters_schema_uri=parameters_schema_uri,
            prediction_schema_uri=prediction_schema_uri,
            description=description,
            serving_container_command=serving_container_command,
            serving_container_args=serving_container_args,
            serving_container_environment_variables=serving_container_environment_variables,
            serving_container_ports=serving_container_ports,
            explanation_metadata=explanation_metadata,
            explanation_parameters=explanation_parameters,
            sync=sync,
        )

        model.wait()

        print(model.display_name)
        print(model.resource_name)
        return model

<br />

如需更多背景資訊，請閱讀 [模型匯入指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)。

## 傳送推論請求

如要向您的 `Model` 傳送線上推論請求，請依照 [從自訂訓練的模型取得推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt) 的操作說明進行：無論您是否使用自訂容器，此流程都相同。

請閱讀 [自訂容器的預測請求與回應需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#inference)。

## 後續步驟

- 如要了解設計搭配 Agent Platform 使用的自訂容器時需要考量的所有事項，請閱讀 [自訂容器需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements)。
