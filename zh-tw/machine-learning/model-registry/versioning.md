---
title: "模型版本管理"
original_title: "Versioning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning"
lastmod: "2026-11-20T00:25:09+00:00"
---

模型版本管理可讓您為同一個模型建立多個版本。透過模型版本管理，您可以有條理地整理模型，方便瀏覽並瞭解各項變更對模型造成了什麼影響。透過 Model Registry，您可以在單一檢視畫面中查看模型及其所有版本。您可以深入查看特定模型版本，確切瞭解其表現。

## 匯入新的模型版本

您可以從 Model Registry 將模型匯入為現有模型的新版本。

### Console

1. 在 Google Cloud 控制台中，前往 **Model Registry** 頁面。
   [前往 Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 在頁面頂端，選取 **Import**。
3. 選取 **Import as new version**。
4. 從下拉式選單中，選取要作為新版本的模型。您可以選擇性地加入版本說明。
5. 您可以選擇性地將此模型設為預設版本。每次使用模型進行預測時，系統都會預先選取預設版本（不過您仍可選取其他版本）。
6. 選取您的區域。
7. 選取 **Continue**。
8. 在 Model settings 中，定義要使用的容器。您可以選擇將模型構件匯入新的預建容器，或匯入現有的自訂容器。如要進一步瞭解容器，請參閱[將模型匯入 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)。
9. 選取 **Continue**。
10. 選用：為模型加入可解釋性支援。
11. 選取 **Import**。

<br />

### REST

在使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：位置。
- <var class="edit" scope="MODEL_DISPLAY_NAME" translate="no">MODEL_DISPLAY_NAME</var>：模型名稱。
- <var class="edit" scope="ARTIFACT_URI" translate="no">ARTIFACT_URI</var>：包含模型構件及其所有支援檔案的目錄路徑。
- <var class="edit" scope="IMAGE_URI" translate="no">IMAGE_URI</var>：要用來做為預測服務自訂容器的 Docker 映像檔。
- <var class="edit" scope="PARENT_MODEL" translate="no">PARENT_MODEL</var>：要上傳版本的模型資源名稱。

HTTP 方法和網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload
```

請求 JSON 主體：

```
{

  "model": {
    "displayName": "MODEL_DISPLAY_NAME",
    "artifactUri": "ARTIFACT_URI",
    "containerSpec": {
       "imageUri": "IMAGE_URI"
    }
   },
 "parentModel": "PARENT_MODEL"
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。

將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/models:upload"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。

將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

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

您應該會收到成功狀態碼（2xx）和空的回應。

<br />

### Python


### Python


    from typing import List

    from google.cloud import aiplatform


    def upload_new_model_version_using_custom_training_pipeline(
        display_name: str,
        script_path: str,
        container_uri,
        model_serving_container_image_uri: str,
        dataset_id: str,
        replica_count: int,
        machine_type: str,
        accelerator_type: str,
        accelerator_count: int,
        parent_model: str,
        args: List[str],
        model_version_aliases: List[str],
        model_version_description: str,
        is_default_version: bool,
        project: str,
        location: str,
    ):
        """
        Uploads a new model version using a custom training pipeline.
        Args:
            display_name: The display name of the model version.
            script_path: The path to the Python script that trains the model.
            container_uri: The URI of the container to use for training.
            model_serving_container_image_uri: The URI of the serving container image to use.
            dataset_id: The ID of the dataset to use for training.
            replica_count: The number of replicas to use for training.
            machine_type: The machine type to use for training.
            accelerator_type: The accelerator type to use for training.
            accelerator_count: The number of accelerators to use for training.
            parent_model: The parent resource name of an existing model.
            args: A list of arguments to pass to the training script.
            model_version_aliases: The aliases of the model version to create.
            model_version_description: The description of the model version.
            is_default_version: Whether the model version is the default version.
            project: The project ID.
            location: The region name.
        Returns:
            The new version of the model.
        """
        # Initialize the client.
        aiplatform.init(project=project, location=location)

        # Create the training job.
        # This job will upload a new, non-default version of the my-training-job model
        job = aiplatform.CustomTrainingJob(
            display_name=display_name,
            script_path=script_path,
            container_uri=container_uri,
            model_serving_container_image_uri=model_serving_container_image_uri,
        )

        # Create dataset
        # This examples uses a TabularDataset, but you can use any dataset type.
        dataset = aiplatform.TabularDataset(dataset_id) if dataset_id else None

        # Run the training job.
        model = job.run(
            dataset=dataset,
            args=args,
            replica_count=replica_count,
            machine_type=machine_type,
            accelerator_type=accelerator_type,
            accelerator_count=accelerator_count,
            parent_model=parent_model,
            model_version_aliases=model_version_aliases,
            model_version_description=model_version_description,
            is_default_version=is_default_version,
        )

        return model

<br />

## 訓練新的模型版本

您可以從 Model Registry 訓練模型的新版本。

### Console

您可以從 Model Registry 為現有模型建立版本。如要進一步瞭解如何在訓練管道中新增或建立模型版本，請參閱 [CustomJob 和模型上傳](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt#custom-job-model-upload)

1. 在 Google Cloud 控制台中，前往 **Model Registry** 頁面。
   [前往 Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 在頁面頂端，選取 **Create**。輸入訓練方法詳細資料，然後選取模型訓練方法。
3. 按一下 **Continue**。
4. 在 Model details 下方，選取 **Train new version** 選項。從下拉式選單中，選取要為其新增版本的模型。加入版本說明。按一下 **Continue**。
5. 在 **Compute and pricing** 區段中，輸入預算，並在準備好時選取 **Start training**。模型訓練完成後，您可以在 Model Registry 中看到新版本。

<br />

### REST

在使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="TRAINING_PIPELINE_NAME" translate="no">TRAINING_PIPELINE_NAME</var>：trainingPipeline 的顯示名稱
- <var class="edit" scope="TRAINING_TASK_INPUT" translate="no">TRAINING_TASK_INPUT</var>：訓練工作的參數。
- <var class="edit" scope="PARENT_MODEL" translate="no">PARENT_MODEL</var>：要上傳版本的模型資源名稱。

HTTP 方法和網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/trainingPipelines
```

請求 JSON 主體：

```
{
  "displayName": "TRAINING_PIPELINE_NAME",
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/custom_task_1.0.0.yaml",
  "trainingTaskInputs":"TRAINING_TASK_INPUT"
  },
  "modelToUpload": {
    "displayName": "MODEL_DISPLAY_NAME",
    "containerSpec": {
       "imageUri": "IMAGE_URI"
    },
  },
  "parentModel": "PARENT_MODEL",
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/trainingPipelines"
```

#### PowerShell (Windows)

將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/trainingPipelines" | Select-Object -Expand Content
```

您應該會收到成功狀態碼（2xx）和空的回應。

<br />

### Python


### Python


    from google.cloud import aiplatform


    def create_default_model_sample(model_id: str, project: str, location: str):
        """
        Initialize a Model resource to represent an existing model version with alias 'default'.
        Args:
            model_id: The ID of the model to initialize. Parent resource name of the model is also accepted.
            project: The project ID.
            location: The region name.
        Returns:
            Model resource.
        """
        # Initialize the client.
        aiplatform.init(project=project, location=location)

        # Initialize the Model resource with the ID 'model_id'. The parent_name of the Model resource can be also
        # 'projects/<your-project-id>/locations/<your-region>/models/<your-model-id>'
        default_model = aiplatform.Model(model_name=model_id)

        return default_model

<br />

## 如何查看模型的所有版本清單

您可以從模型版本的詳細資料頁面選擇部署及測試模型、設定批次推論，以及視模型類型進行評估。您也可以直接從版本詳細資料頁面查看用來訓練模型版本的資料集。

### Console

您可以從 Model Registry 查看模型所有版本的清單。這有助於您一目瞭然地掌握資訊，並協助整理模型。

1. 在 Google Cloud 控制台中，前往 **Model Registry** 頁面。
   [前往 Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 在 Name 欄下方，選取有多個版本的模型名稱。版本頁面隨即開啟。
3. 系統會顯示所有版本及其相關版本 ID 的清單。

<br />

### REST

在使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：與此模型相關聯的專案 ID
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：與特定模型相關聯的 ID。

HTTP 方法和網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。

執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。

執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID" | Select-Object -Expand Content
```

您應該會收到成功狀態碼（2xx）和空的回應。

<br />

### Python


### Python


    from google.cloud import aiplatform


    def list_model_versions_sample(model_id: str, project: str, location: str):
        """
        List all model versions of a model.
        Args:
            model_id: The ID of the model to list. Parent resource name of the model is also accepted.
            project: The project ID.
            location: The region name.
        Returns:
            versions: List of model versions.
        """
        # Initialize the client.
        aiplatform.init(project=project, location=location)

        # Initialize the Model Registry resource with the ID 'model_id'.The parent_name of Model resource can be also
        # 'projects/<your-project-id>/locations/<your-region>/models/<your-model-id>'
        model_registry = aiplatform.models.ModelRegistry(model=model_id)

        # List all model versions of the model.
        versions = model_registry.list_versions()

        return versions

<br />

## 如何查看模型版本詳細資料

您可以從 Model Registry 查看模型及所有模型版本。從 Model Registry 選取模型後，詳細資料頁面會顯示模型詳細資料和特定模型版本詳細資料。在詳細資料畫面中，您可以評估及測試模型版本、執行批次推論，或將模型部署至端點以進行線上推論。

### Console

請按照下列指示查看模型詳細資料頁面。如要查看版本詳細資料，請按一下版本名稱。

1. 在 Google Cloud 控制台中，前往 **Model Registry** 頁面。
   [前往 Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 從 Gemini Enterprise Agent Platform Model Registry 中，按一下模型名稱以開啟模型詳細資料頁面。
3. 系統會顯示所有版本及其相關版本 ID 的清單。模型版本會以資料列區分。模型版本詳細資料包括版本 ID、模型別名、狀態、說明和標籤。
4. 如要查看其中一個模型版本的詳細資料，請選取版本 ID。模型詳細資料頁面隨即開啟。
5. 在詳細資料頁面中，您可以評估、部署及測試、使用批次預測，並進一步查看版本詳細資料。此外，您也可以在這個頁面中使用 [Agent Platform Model Evaluation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction.md.txt) 來比較模型版本。

### Python


### Python


    from google.cloud import aiplatform


    def get_model_version_info_sample(
        model_id: str, version_id: str, project: str, location: str
    ):
        """
        Get model version info.
        Args:
            model_id: The ID of the model.
            version_id: The version ID of the model version.
            project: The project ID.
            location: The region name.
        Returns:
            VersionInfo resource.
        """

        # Initialize the client.
        aiplatform.init(project=project, location=location)

        # Initialize the Model Registry resource with the ID 'model_id'.The parent_name of Model resource can be also
        # 'projects/<your-project-id>/locations/<your-region>/models/<your-model-id>'
        model_registry = aiplatform.models.ModelRegistry(model=model_id)

        # Get model version info with the version 'version_id'.
        model_version_info = model_registry.get_version_info(version=version_id)

        return model_version_info

<br />
