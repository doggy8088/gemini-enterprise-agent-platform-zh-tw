---
title: "將 TensorBoard 用於自訂訓練"
original_title: "TensorBoard training"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!NOTE]
> 如要查看為使用自訂容器的自訂訓練工作啟用 TensorBoard 的範例，
> 請在您選擇的環境中執行下列筆記本：
>
> - "Vertex AI TensorBoard custom training with prebuilt containers"：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_prebuilt_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_custom_training_with_prebuilt_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_custom_training_with_prebuilt_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_prebuilt_container.ipynb)
> - "Vertex AI TensorBoard custom training with custom containers"：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_custom_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_custom_training_with_custom_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_custom_training_with_custom_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_custom_container.ipynb)

使用自訂訓練來訓練模型時，您可以設定
訓練工作，讓它自動將 Vertex AI TensorBoard
記錄上傳至 Vertex AI TensorBoard。

您可以利用這項整合功能近乎即時地監控訓練，因為
Vertex AI TensorBoard 會在 Vertex AI TensorBoard
記錄寫入 Cloud Storage 時即時串流傳入。

初始設定請參閱
[設定 Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt)。

### 訓練指令碼的變更

您的訓練指令碼必須設定為將 TensorBoard 記錄寫入
Cloud Storage 值區，其位置會由 Gemini Enterprise Agent Platform Training
Service 透過預先定義的環境
變數 `AIP_TENSORBOARD_LOG_DIR` 自動提供。

通常的做法是將 `os.environ['AIP_TENSORBOARD_LOG_DIR']`
作為記錄目錄，提供給開放原始碼 TensorBoard 記錄寫入 API。`AIP_TENSORBOARD_LOG_DIR` 的位置
通常以 `staging_bucket`
變數設定。

如要在 TensorFlow 2.x 中設定訓練指令碼，請建立 TensorBoard
callback，並將 `log_dir` 變數設為 `os.environ['AIP_TENSORBOARD_LOG_DIR']`，
接著將該 TensorBoard callback 加入 TensorFlow `model.fit` callbacks
清單中。

```
  tensorboard_callback = tf.keras.callbacks.TensorBoard(
       log_dir=os.environ['AIP_TENSORBOARD_LOG_DIR'],
       histogram_freq=1
  )
  
  model.fit(
       x=x_train,
       y=y_train,
       epochs=epochs,
       validation_data=(x_test, y_test),
       callbacks=[tensorboard_callback],
  )
  
```

進一步瞭解 [Agent Platform 如何](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#environment-variables)
在您的自訂訓練環境中設定環境變數。

### 建立自訂訓練工作

下列範例示範如何建立您自己的自訂訓練工作。

如需建立自訂訓練工作的詳細範例，請參閱
[Hello custom training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/overview.md.txt)。如需
建置自訂訓練容器的步驟，請參閱
[建立用於訓練的自訂容器映像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)。

如要建立自訂訓練工作，請使用 Vertex AI SDK for Python 或 REST。

### Python

### Python

    def create_training_pipeline_custom_job_sample(
        project: str,
        location: str,
        staging_bucket: str,
        display_name: str,
        script_path: str,
        container_uri: str,
        model_serving_container_image_uri: str,
        dataset_id: Optional[str] = None,
        model_display_name: Optional[str] = None,
        args: Optional[List[Union[str, float, int]]] = None,
        replica_count: int = 0,
        machine_type: str = "n1-standard-4",
        accelerator_type: str = "ACCELERATOR_TYPE_UNSPECIFIED",
        accelerator_count: int = 0,
        training_fraction_split: float = 0.8,
        validation_fraction_split: float = 0.1,
        test_fraction_split: float = 0.1,
        sync: bool = True,
        tensorboard_resource_name: Optional[str] = None,
        service_account: Optional[str] = None,
    ):
        aiplatform.init(project=project, location=location, staging_bucket=staging_bucket)

        job = aiplatform.CustomTrainingJob(
            display_name=display_name,
            script_path=script_path,
            container_uri=container_uri,
            model_serving_container_image_uri=model_serving_container_image_uri,
        )

        # This example uses an ImageDataset, but you can use another type
        dataset = aiplatform.ImageDataset(dataset_id) if dataset_id else None

        model = job.run(
            dataset=dataset,
            model_display_name=model_display_name,
            args=args,
            replica_count=replica_count,
            machine_type=machine_type,
            accelerator_type=accelerator_type,
            accelerator_count=accelerator_count,
            training_fraction_split=training_fraction_split,
            validation_fraction_split=validation_fraction_split,
            test_fraction_split=test_fraction_split,
            sync=sync,
            tensorboard=tensorboard_resource_name,
            service_account=service_account,
        )

        model.wait()

        print(model.display_name)
        print(model.resource_name)
        print(model.uri)
        return model

- `project`：。您可以在 Google Cloud 控制台的[歡迎](https://console.cloud.google.com/welcome)頁面找到這些 ID。  
- `location`：執行 CustomJob 的位置。這應該與提供的 TensorBoard 執行個體位於相同位置。
- `staging_bucket`：在 API 呼叫期間用來暫存構件（包括 TensorBoard 記錄）的 Cloud Storage 值區。
- `display_name`：自訂訓練工作的顯示名稱。
- `script_path`：相對於本機檔案系統工作目錄的路徑，指向作為訓練程式碼進入點的指令碼。
- `container_uri`：訓練容器映像的 URI，可以是 Gemini Enterprise Agent Platform 的[預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)或[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview.md.txt)。
- `model_serving_container_image_uri`：適合用來提供訓練指令碼所產生模型的模型供應容器映像 URI。
- `dataset_id`：用於訓練的資料集 ID 編號。
- `model_display_name`：已訓練模型的顯示名稱。
- `args`：要傳遞給 Python 指令碼的命令列引數。
- `replica_count`：要使用的工作者複本數量。在大多數情況下，[第一個工作者集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#configure_distributed_training)請設為 1。
- `machine_type`：要使用的 VM 類型。如需支援的 VM 清單，請參閱[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)
- `accelerator_type`：要附加至資源集區中每個 VM 的 GPU 類型。如需支援的 GPU 清單，請參閱 [GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#specifying_gpus)。
- `accelerator_count` 要附加至資源集區中每個 VM 的 GPU 數量。預設值為 `1`。
- `training_fraction_split`：用於訓練模型的資料集比例。
- `validation_fraction_split`：用於驗證模型的資料集比例。
- `test_fraction_split`：用於評估模型的資料集比例。
- `sync`：是否同步執行此方法。
- `tensorboard_resource_name`：CustomJob 將上傳 TensorBoard 記錄的 Vertex TensorBoard 執行個體資源名稱。
- `service_account`：搭配 TensorBoard 執行時為必要項目。請參閱[建立具備必要權限的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create-service-account)。

### REST


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：執行 `CustomJob` 的位置，例如 us-central1。這應該與提供的 TensorBoard 執行個體位於相同位置。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var translate="no">TENSORBOARD_INSTANCE_NAME</var>：（必要）儲存 Vertex AI TensorBoard 記錄的現有 Vertex AI TensorBoard 執行個體完整名稱：  
  ``projects/`PROJECT_ID`/locations/`LOCATION_ID`/tensorboards/TENSORBOARD_INSTANCE_ID``  
  注意：如果 tensorboard 執行個體不是現有的執行個體，建立 customJobs 時會擲回 404。
- <var translate="no">GCS_BUCKET_NAME</var>：在[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create_storage_bucket)期間建立的 Cloud Storage 值區名稱。請使用專屬且不可預測的名稱（例如加入隨機後置字元）。  
- <var translate="no">USER_SA_EMAIL</var>：（必要）先前步驟中建立的服務帳戶，或您自己的服務帳戶。"USER_SA_NAME@${PROJECT_ID}.iam.gserviceaccount.com"
- <var translate="no">TRAINING_CONTAINER</var>：TRAINING_CONTAINER。
- <var translate="no">INVOCATION_TIMESTAMP</var>："$(date +'%Y%m%d-%H%M%S')"
- <var translate="no">JOB_NAME</var>："tensorboard-example-job-${INVOCATION_TIMESTAMP}"
- <var translate="no">BASE_OUTPUT_DIR</var>：（必要）寫入所有訓練輸出的 Google Cloud 路徑。"gs://$GCS_BUCKET_NAME/$JOB_NAME"


HTTP 方法與 URL：

    POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/customJobs


請求 JSON 主體：

```
{
"displayName": JOB_NAME,
"jobSpec":{
"workerPoolSpecs":[
  {
    "replicaCount": "1",
     "machineSpec": {
        "machineType": "n1-standard-8",
      },
      "containerSpec": {
        "imageUri": TRAINING_CONTAINER,
      }
    }
  ],
  
  "base_output_directory": {
  "output_uri_prefix": BASE_OUTPUT_DIR,
   },
  "serviceAccount": USER_SA_EMAIL,
  "tensorboard": TENSORBOARD_INSTANCE_NAME,
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

```
cat > request.json << 'EOF'
{
"displayName": JOB_NAME,
"jobSpec":{
"workerPoolSpecs":[
  {
    "replicaCount": "1",
     "machineSpec": {
        "machineType": "n1-standard-8",
      },
      "containerSpec": {
        "imageUri": TRAINING_CONTAINER,
      }
    }
  ],
  
  "base_output_directory": {
  "output_uri_prefix": BASE_OUTPUT_DIR,
   },
  "serviceAccount": USER_SA_EMAIL,
  "tensorboard": TENSORBOARD_INSTANCE_NAME,
  }
}
EOF
```


接著執行下列指令來傳送您的 REST 請求：

    curl -X POST \
         -H "Authorization: Bearer $(gcloud auth print-access-token)" \
         -H "Content-Type: application/json; charset=utf-8" \
         -d @request.json \
         "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/customJobs"

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

```
@'
{
"displayName": JOB_NAME,
"jobSpec":{
"workerPoolSpecs":[
  {
    "replicaCount": "1",
     "machineSpec": {
        "machineType": "n1-standard-8",
      },
      "containerSpec": {
        "imageUri": TRAINING_CONTAINER,
      }
    }
  ],
  
  "base_output_directory": {
  "output_uri_prefix": BASE_OUTPUT_DIR,
   },
  "serviceAccount": USER_SA_EMAIL,
  "tensorboard": TENSORBOARD_INSTANCE_NAME,
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


接著執行下列指令來傳送您的 REST 請求：

    $cred = gcloud auth print-access-token
    $headers = @{ "Authorization" = "Bearer $cred" }

    Invoke-WebRequest `
        -Method POST `
        -Headers $headers `
        -ContentType: "application/json; charset=utf-8" `
        -InFile request.json `
        -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/customJobs" | Select-Object -Expand Content

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/customJobs/CUSTOM_JOB_ID",
  "displayName": "DISPLAY_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "n1-standard-8"
        },
        "replicaCount": "1",
        "diskSpec": {
          "bootDiskType": "pd-ssd",
          "bootDiskSizeGb": 100
        },
        "containerSpec": {
          "imageUri": "IMAGE_URI"
        }
      }
    ],
    "serviceAccount": "SERVICE_ACCOUNT",
    "baseOutputDirectory": {
      "outputUriPrefix": "OUTPUT_URI_PREFIX"
    },
    "tensorboard": "projects//locations/LOCATION_ID/tensorboards/tensorboard-id"
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "CREATE-TIME",
  "updateTime": "UPDATE-TIME"
}
```

## 後續步驟

- 查看[檢視 Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-view.md.txt#custom-training)。
- 瞭解如何使用 [Cloud Profiler](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler.md.txt) 讓自訂訓練工作的效能最佳化。
