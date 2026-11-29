---
title: "匯入模型"
original_title: "Import Model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model"
lastmod: "2026-11-20T00:25:30+00:00"
---

本指南說明如何將模型匯入 Gemini Enterprise Agent Platform Model Registry。匯入模型後，模型會顯示在 Model Registry 中。您可以從 Model Registry 將匯入的模型部署到端點並執行推論。

## 必要角色


如要取得匯入模型所需的權限，

請要求管理員授予您專案的 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。


如要進一步瞭解如何授予角色，請參閱 [管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 預先建置或自訂容器

匯入模型時，您會將模型與一個容器建立關聯，供 Agent Platform 執行推論請求。您可以使用 Agent Platform 提供的[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)，或使用您自行建置並推送至 Artifact Registry 的[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)。

如果您的模型符合下列需求，可以使用預先建置容器：

- 以 Python 3.7 以上版本訓練
- 使用 TensorFlow、PyTorch、scikit-learn 或 XGBoost 訓練
- 已匯出以符合[預先建置推論容器其中一種的架構專屬需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts#framework-requirements)

如果您要匯入先前已[匯出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular.md.txt)的表格 AutoML 模型，則必須使用 Agent Platform 提供的特定自訂容器。

否則，請建立新的[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)，或使用您已在 Artifact Registry 中的現有自訂容器。

## 將模型成品上傳至 Cloud Storage

您必須將模型成品儲存在 Cloud Storage 值區中，且該值區的區域必須與您使用的地區端點相符。

如果您的 Cloud Storage 值區位於不同的 Google Cloud 專案中，您需要[授予 Agent Platform 存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#different-project)，讓其讀取您的模型成品。

如果您使用預先建置容器，請確認模型成品的檔案名稱與下列範例完全相符：

- TensorFlow SavedModel：`saved_model.pb`
- PyTorch：`model.mar`
- scikit-learn：`model.joblib`
- XGBoost：`model.bst` 或 `model.joblib`

進一步瞭解[匯出模型成品以進行推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts.md.txt)。

> [!WARNING]
> **警告：** 為避免延遲增加，請確認成品值區位於與您使用的端點相同的區域。

## 使用 Google Cloud 控制台匯入模型

如要使用 Google Cloud 控制台匯入模型，請執行下列步驟：

1. 在 Google Cloud 控制台中，前往 Agent Platform **Models** 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 按一下 **Import**。

3. 選取 **Import as new model** 以匯入新模型。

4. 選取 **Import as new version** 將模型匯入為現有模型的版本。
   如要進一步瞭解模型版本管理，請參閱 [模型版本管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning.md.txt)。

5. **Name and region**：輸入模型的名稱。選取與值區區域及您使用的 Agent Platform 地區端點相符的區域。按一下 **Continue**。

6. 如果您展開 **Advanced options**，可以選擇新增 [客戶管理的加密金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。

視您使用的容器類型而定，請選取下方適當的分頁。

### Prebuilt container

1. 選取 **Import model artifacts into a new prebuilt container**。

2. 選取您用來訓練模型的 **Model framework** 與 **Model framework version**。

3. 如果您想使用 GPU 來提供推論服務，請將 **Accelerator type** 設為 **GPUs**。

   GPU 類型稍後再選取，屆時請參閱[將模型部署到端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)。
4. 指定含有模型成品的目錄所在的 Cloud Storage 路徑。

   例如，`gs://BUCKET_NAME/models/`。
5. 將 **Predict schemata** 留白。

6. 如要匯入模型*且不*設定 Vertex Explainable AI，請按一下 **Import**。

   匯入完成後，您的模型會顯示在 **Models** 頁面。

   否則，請繼續在 **Explainability** 分頁中輸入可解釋性設定，以設定模型。進一步瞭解 [可解釋性設定](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations#import-model-example)。

### Custom container

1. 選取 **Import an existing custom container**。

2. 設定容器映像檔 URI。

3. 如果您想[在容器映像檔之外另外提供模型成品](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#artifacts)，請指定含有模型成品的目錄所在的 Cloud Storage 路徑。

   例如，`gs://BUCKET_NAME/models/`。
4. 為其他任何欄位指定值。

   進一步瞭解這些[選填欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt#create-model)。
5. 如要匯入模型*且不*設定 Vertex Explainable AI，請按一下 **Import**。

   匯入完成後，您的模型會顯示在 **Models** 頁面。

   否則，請繼續在 **Explainability** 分頁中輸入可解釋性設定，以設定模型。進一步瞭解 [可解釋性設定](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations#import-model-example)。

### AutoML tabular container

1. 選取 **Import an existing custom container**。

2. 在 **Container image** 欄位中，輸入 `MULTI_REGION-docker.pkg.dev/vertex-ai/automl-tabular/prediction-server-v1:latest`。

   將 `MULTI_REGION` 替換為 `us`、`europe` 或 `asia`，以選擇要從哪個 Docker 存放庫提取 Docker 映像檔。各存放庫提供相同的 Docker 映像檔，但選擇最接近執行 Docker 的機器的 [Artifact Registry 多區域](https://docs.cloud.google.com/artifact-registry/docs/repo-locations#location-mr)，或許可以降低延遲。
3. 在 **Package location** 欄位中，指定含有模型成品的目錄所在的 Cloud Storage 路徑。

   路徑類似下列範例：

   `gs://BUCKET_NAME/models-MODEL_ID/tf-saved-model/TIMESTAMP/`
4. 將所有其他欄位留白。

5. 按一下 **Import**。

   匯入完成後，您的模型會顯示在 **Models** 頁面。您可以像使用其他 AutoML 表格模型一樣使用這個模型，不同之處在於，匯入的 AutoML 表格模型不支援 Vertex Explainable AI。

## 以程式設計方式匯入模型

下列範例說明如何使用各種工具匯入模型：

> [!WARNING]
> **警告：** 請勿在每 2 秒內多次呼叫 [UploadModel](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/upload.md.txt) 或 [DeployModel](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel.md.txt)。

### gcloud

下列範例使用 [`gcloud ai models upload` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload)：

```bash
gcloud ai models upload \
  --region=LOCATION \
  --display-name=MODEL_NAME \
  --container-image-uri=IMAGE_URI \
  --artifact-uri=PATH_TO_MODEL_ARTIFACT_DIRECTORY
```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">MODEL_NAME</var>：`Model` 的顯示名稱。
- <var translate="no">IMAGE_URI</var>：要用於提供推論服務的容器映像檔 URI。例如，`us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-1:latest`。請使用[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)或[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)。
- <var translate="no">PATH_TO_MODEL_ARTIFACT_DIRECTORY</var>：Cloud Storage URI（以 `gs://` 開頭），指向 Cloud Storage 中含有[模型成品](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts.md.txt)的目錄。

上述範例示範了匯入大多數模型所需的所有旗標。如果您不是使用預先建置容器進行推論，那麼您可能需要指定一些額外的[選填旗標](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload#OPTIONAL-FLAGS)，讓 Agent Platform 能夠使用您的容器映像檔。這些以 `--container-` 開頭的旗標，對應至您的 `Model` 的 [`containerSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt#modelcontainerspec) 欄位。

### REST

請使用下列程式碼範例，透過 [`model` 資源的 `upload` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/upload.md.txt)上傳模型。


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- <var translate="no">MODEL_NAME</var>：`Model` 的顯示名稱。
- <var translate="no">MODEL_DESCRIPTION</var>：選填。模型的說明。
- <var translate="no">IMAGE_URI</var>：要用於提供推論服務的容器映像檔 URI。例如，`us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-1:latest`。請使用[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)或[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)。
- <var translate="no">PATH_TO_MODEL_ARTIFACT_DIRECTORY</var>：Cloud Storage URI（以 `gs://` 開頭），指向 Cloud Storage 中含有[模型成品](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts.md.txt)的目錄。如果您使用自訂容器，這個變數與 `artifactUri` 欄位皆為選填。
- `labels`：選填。任何用來整理模型的鍵值組。例如：
  - "env": "prod"
  - "tier": "backend"
- 請為您要套用到此訓練管道的任何標籤指定 <var translate="no">LABEL_NAME</var> 與 <var translate="no">LABEL_VALUE</var>。


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload
```


請求 JSON 主體：

```
{
  "model": {
    "displayName": "MODEL_NAME",
    "predictSchemata": {},
    "containerSpec": {
      "imageUri": "IMAGE_URI"
    },
    "artifactUri": "PATH_TO_MODEL_ARTIFACT_DIRECTORY",
    "labels": {
      "LABEL_NAME_1": "LABEL_VALUE_1",
      "LABEL_NAME_2": "LABEL_VALUE_2"
    }
  }
}

```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI），以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload" | Select-Object -Expand Content
```

#### Response

```
{
"name": "projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UploadModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-10T23:44:21.777760Z",
      "updateTime": "2020-11-10T23:44:21.777760Z"
    }
  }
}
```

### Java


在試用此範例之前，請先依照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定說明操作。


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

      ModelContainerSpec modelContainerSpec =
          ModelContainerSpec.newBuilder().setImageUri(imageUri).build();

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


在試用此範例之前，請先依照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定說明操作。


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
      command: [],
      args: [],
      env: [],
      ports: [],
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

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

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

如要匯入已啟用 Vertex Explainable AI 設定的模型，請參閱 [Vertex Explainable AI 模型匯入範例](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations#import-model-example)。

### Get operation status


部分請求會啟動需要時間才能完成的長時間執行作業。這些請求會傳回作業名稱，您可以用來查看作業狀態或取消作業。Agent Platform 提供了輔助方法，可針對長時間執行作業進行呼叫。詳情請參閱 [使用長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations.md.txt)。

<br />

## Limitations

- Model Registry 支援的最大模型大小為 1 TB。

## What's next

- 將模型部署到端點，[以程式設計方式部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)，或[使用 Google Cloud 控制台部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)。
