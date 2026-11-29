---
title: "持續性資源"
original_title: "Persistent Resources"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/persistent-resources"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Gemini Enterprise Agent Platform 持續性資源是可長期執行的叢集，可用來執行自訂訓練工作與管線執行。將持續性資源用於管線執行，有助於確保運算資源可用性並縮短管線工作啟動時間。持續性資源支援自訂訓練工作支援的所有 VM 與 GPU。如要進一步瞭解持續性資源，請參閱[持續性資源總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-overview.md.txt)。

本頁說明如何執行下列操作：

- [建立持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/persistent-resources.md.txt#create-persistent-resource)

- [使用持續性資源建立管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/persistent-resources.md.txt#create-pipeline-run)

## 開始之前

建立使用持續性資源的管線執行之前，您必須先完成下列先決條件。

### 定義並編譯管線

[定義管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt#define_your_workflow_using_kubeflow_pipelines_dsl_package)，然後[將管線定義編譯為 YAML 檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt#compile_your_pipeline_into_a_yaml_file)。如要進一步瞭解如何定義及編譯管線，請參閱[建立管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。

### 必要的 IAM 角色


如要取得建立持續性資源所需的權限，請要求管理員將
[Agent Platform Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.admin) (`roles/aiplatform.admin`) IAM 角色授予您的專案。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這個預先定義的角色包含建立持續性資源所需的
`aiplatform.persistentResources.create` 權限。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得這項權限。

## 建立持續性資源

請使用下列範例建立可與管線執行建立關聯的持續性資源。如要進一步瞭解如何建立持續性資源，請參閱[建立持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-create.md.txt)。

### gcloud

如要建立可與管線執行建立關聯的持續性資源，請搭配 `--enable-custom-service-account` 旗標使用 [`gcloud ai persistent-resources create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/persistent-resources/create.md.txt)。

持續性資源可以有一或多個資源集區。如要在持續性資源中建立多個資源集區，請指定多個
`--resource-pool-spec` 旗標。

您可以將所有資源集區設定指定為指令列的一部分，或使用 `--config` 旗標指定含有這些設定的 YAML 檔案路徑。


使用下列任一指令資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 要建立持續性資源之 Google Cloud 專案的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 要建立持續性資源的區域。如要查看支援的區域清單，請參閱[功能可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var class="edit" scope="PERSISTENT_RESOURCE_ID" translate="no">PERSISTENT_RESOURCE_ID</var>: 持續性資源的專屬使用者定義 ID。開頭必須為字母，結尾必須為字母或數字，且僅能包含小寫字母、數字和連字號 (-)。
- <var class="edit" scope="DISPLAY_NAME" translate="no">DISPLAY_NAME</var>: 選填。持續性資源的顯示名稱。
- <var class="edit" scope="MACHINE_TYPE" translate="no">MACHINE_TYPE</var>: 要使用的虛擬機器 (VM) 類型。如要查看支援的 VM 清單，請參閱[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。這個欄位對應 `ResourcePool` API 訊息中的 `machineSpec.machineType` 欄位。
- <var class="edit" scope="REPLICA_COUNT" translate="no">REPLICA_COUNT</var>: 選填。如果您不想使用自動調整資源配置，請指定要為資源集區建立的副本數量。這個欄位對應 `ResourcePool` API 訊息中的 `replicaCount` 欄位。如果您未指定 <var translate="no">MIN_REPLICA_COUNT</var> 和 <var translate="no">MAX_REPLICA_COUNT</var> 欄位，就必須指定副本數量。
- <var class="edit" scope="MIN_REPLICA_COUNT" translate="no">MIN_REPLICA_COUNT</var>: 選填。如果您要為資源集區使用自動調整資源配置，請指定副本數量的最小值。如要使用自動調整資源配置，必須同時指定 <var translate="no">MIN_REPLICA_COUNT</var> 和 <var translate="no">MAX_REPLICA_COUNT</var>。
- <var class="edit" scope="MAX_REPLICA_COUNT" translate="no">MAX_REPLICA_COUNT</var>: 選填。如果您要為資源集區使用自動調整資源配置，請指定副本數量的最大值。如要使用自動調整資源配置，必須同時指定 <var translate="no">MIN_REPLICA_COUNT</var> 和 <var translate="no">MAX_REPLICA_COUNT</var>。
- <var class="edit" scope="CONFIG" translate="no">CONFIG</var>: 持續性資源 YAML 設定檔的路徑，其中包含 `ResourcePool` 規格清單。如果某個選項同時在設定檔和指令列引數中指定，指令列引數會優先於設定檔。請注意，含有底線的鍵會被視為無效。

  YAML 設定檔範例：

  ```
  resourcePoolSpecs:
    machineSpec:
      machineType: n1-standard-4
    replicaCount: 1
      
  ```


請執行下列指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources create \
    --persistent-resource-id=PERSISTENT_RESOURCE_ID \
    --display-name=DISPLAY_NAME \
    --project=PROJECT_ID \
    --region=LOCATION \
    --resource-pool-spec="replica-count=REPLICA_COUNT,machine-type=MACHINE_TYPE,min-replica-count=MIN_REPLICA_COUNT,max-replica-count=MAX_REPLICA_COUNT" \
    --enable-custom-service-account
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources create `
    --persistent-resource-id=PERSISTENT_RESOURCE_ID `
    --display-name=DISPLAY_NAME `
    --project=PROJECT_ID `
    --region=LOCATION `
    --resource-pool-spec="replica-count=REPLICA_COUNT,machine-type=MACHINE_TYPE,min-replica-count=MIN_REPLICA_COUNT,max-replica-count=MAX_REPLICA_COUNT" `
    --enable-custom-service-account
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources create ^
    --persistent-resource-id=PERSISTENT_RESOURCE_ID ^
    --display-name=DISPLAY_NAME ^
    --project=PROJECT_ID ^
    --region=LOCATION ^
    --resource-pool-spec="replica-count=REPLICA_COUNT,machine-type=MACHINE_TYPE,min-replica-count=MIN_REPLICA_COUNT,max-replica-count=MAX_REPLICA_COUNT" ^
    --enable-custom-service-account
```

您應該會收到類似下列的回應：

```
Using endpoint [https://us-central1-aiplatform.googleapis.com/]
Operation to create PersistentResource [projects/PROJECT_NUMBER/locations/us-central1/persistentResources/mypersistentresource/operations/OPERATION_ID] is submitted successfully.

You can view the status of your PersistentResource create operation with the command

  $ gcloud ai operations describe projects/sample-project/locations/us-central1/operations/OPERATION_ID
```

`gcloud` 指令範例：

```
gcloud ai persistent-resources create \
    --persistent-resource-id=my-persistent-resource \
    --region=us-central1 \
    --resource-pool-spec="replica-count=4,machine-type=n1-standard-4"
    --enable-custom-service-account
```

#### 進階 `gcloud` 設定

如果您想指定前述範例中沒有提供的設定選項，可以使用 `--config` 旗標，指定本機環境中 `config.yaml` 檔案的路徑，該檔案包含 [`persistentResources`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources.md.txt) 的欄位。例如：

```
gcloud ai persistent-resources create \
    --persistent-resource-id=PERSISTENT_RESOURCE_ID \
    --project=PROJECT_ID \
    --region=LOCATION \
    --config=CONFIG
    --enable-custom-service-account
```

### Python


嘗試這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Python 設定操作說明進行。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如要進一步瞭解，請參閱[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

如要建立可搭配管線執行使用的[持續性資源](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.types.PersistentResource.md.txt)，請在建立持續性資源時，將 `ResourceRuntimeSpec` 物件中的 `enable_custom_service_account` 參數設為 `True`。

<br />

```python
from google.cloud.aiplatform.preview import persistent_resource
from google.cloud.aiplatform_v1beta1.types.persistent_resource import ResourcePool
from google.cloud.aiplatform_v1beta1.types.machine_resources import MachineSpec

my_example_resource = persistent_resource.PersistentResource.create(
    persistent_resource_id='PERSISTENT_RESOURCE_ID',
    display_name='DISPLAY_NAME',
    resource_pools=[
        ResourcePool(
            machine_spec=MachineSpec(
                machine_type='MACHINE_TYPE'
            ),
            replica_count=REPLICA_COUNT
        )
    ],
    enable_custom_service_account=True,
)
```

請替換下列項目：

- <var translate="no">PERSISTENT_RESOURCE_ID</var>: 持續性資源的專屬使用者定義 ID。ID 僅能包含小寫字母、數字和連字號 (`-`)。第一個字元必須是小寫字母，最後一個字元必須是小寫字母或數字。
- <var translate="no">DISPLAY_NAME</var>: 選填。持續性資源的顯示名稱。
- <var translate="no">MACHINE_TYPE</var>: 要使用的虛擬機器 (VM) 類型。如要查看支援的 VM 清單，請參閱[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。這個欄位對應 `ResourcePool` API 訊息中的 `machineSpec.machineType` 欄位。
- <var translate="no">REPLICA_COUNT</var>: 建立此資源集區時要建立的副本數量。

### REST

如要建立可與管線執行建立關聯的 [`PersistentResource`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources.md.txt#PersistentResource) 資源，請使用
[`persistentResources/create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources/create.md.txt)
方法傳送 POST 要求，並在要求主體中將 `enable_custom_service_account` 參數設為
`true`。

持續性資源可以有一或多個資源集區。您可以將每個資源集區設定為使用固定數量的副本或自動調整資源配置。


使用任何要求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 要建立持續性資源之 Google Cloud 專案的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 要建立持續性資源的區域。如要查看支援的區域清單，請參閱[功能可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var class="edit" scope="PERSISTENT_RESOURCE_ID" translate="no">PERSISTENT_RESOURCE_ID</var>: 持續性資源的專屬使用者定義 ID。開頭必須為字母，結尾必須為字母或數字，且僅能包含小寫字母、數字和連字號 (-)。
- <var class="edit" scope="DISPLAY_NAME" translate="no">DISPLAY_NAME</var>: 選填。持續性資源的顯示名稱。
- <var class="edit" scope="MACHINE_TYPE" translate="no">MACHINE_TYPE</var>: 要使用的虛擬機器 (VM) 類型。如要查看支援的 VM 清單，請參閱[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。這個欄位對應 `ResourcePool` API 訊息中的 `machineSpec.machineType` 欄位。
- <var class="edit" scope="REPLICA_COUNT" translate="no">REPLICA_COUNT</var>: 選填。如果您不想使用自動調整資源配置，請指定要為資源集區建立的副本數量。這個欄位對應 `ResourcePool` API 訊息中的 `replicaCount` 欄位。如果您未指定 <var translate="no">MIN_REPLICA_COUNT</var> 和 <var translate="no">MAX_REPLICA_COUNT</var> 欄位，就必須指定副本數量。
- <var class="edit" scope="MIN_REPLICA_COUNT" translate="no">MIN_REPLICA_COUNT</var>: 選填。如果您要為資源集區使用自動調整資源配置，請指定副本數量的最小值。如要使用自動調整資源配置，必須同時指定 <var translate="no">MIN_REPLICA_COUNT</var> 和 <var translate="no">MAX_REPLICA_COUNT</var>。
- <var class="edit" scope="MAX_REPLICA_COUNT" translate="no">MAX_REPLICA_COUNT</var>: 選填。如果您要為資源集區使用自動調整資源配置，請指定副本數量的最大值。如要使用自動調整資源配置，必須同時指定 <var translate="no">MIN_REPLICA_COUNT</var> 和 <var translate="no">MAX_REPLICA_COUNT</var>。


HTTP 方法與網址：

```
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources?persistent_resource_id=PERSISTENT_RESOURCE_ID
```


要求 JSON 主體：

```
{
  "display_name": "DISPLAY_NAME",
  "resource_pools": [
    {
      "machine_spec": {
        "machine_type": "MACHINE_TYPE"
      },
      "replica_count": REPLICA_COUNT,
      "autoscaling_spec": {
        "min_replica_count": MIN_REPLICA_COUNT,
        "max_replica_count": MAX_REPLICA_COUNT
      }
    }
  ],
  "resource_runtime_spec": {
    "service_account_spec": {
      "enable_custom_service_account": true
    }
  }
}
```

如要傳送要求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，使用使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將要求主體儲存在名為 `request.json` 的檔案中。請在終端機中執行下列指令，在目前目錄中建立或覆寫這個檔案：

```
cat > request.json << 'EOF'
{
  "display_name": "DISPLAY_NAME",
  "resource_pools": [
    {
      "machine_spec": {
        "machine_type": "MACHINE_TYPE"
      },
      "replica_count": REPLICA_COUNT,
      "autoscaling_spec": {
        "min_replica_count": MIN_REPLICA_COUNT,
        "max_replica_count": MAX_REPLICA_COUNT
      }
    }
  ],
  "resource_runtime_spec": {
    "service_account_spec": {
      "enable_custom_service_account": true
    }
  }
}
EOF
```


接著執行下列指令來傳送 REST 要求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources?persistent_resource_id=PERSISTENT_RESOURCE_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，使用使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將要求主體儲存在名為 `request.json` 的檔案中。請在終端機中執行下列指令，在目前目錄中建立或覆寫這個檔案：

```
@'
{
  "display_name": "DISPLAY_NAME",
  "resource_pools": [
    {
      "machine_spec": {
        "machine_type": "MACHINE_TYPE"
      },
      "replica_count": REPLICA_COUNT,
      "autoscaling_spec": {
        "min_replica_count": MIN_REPLICA_COUNT,
        "max_replica_count": MAX_REPLICA_COUNT
      }
    }
  ],
  "resource_runtime_spec": {
    "service_account_spec": {
      "enable_custom_service_account": true
    }
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


接著執行下列指令來傳送 REST 要求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources?persistent_resource_id=PERSISTENT_RESOURCE_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/persistentResources/mypersistentresource/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreatePersistentResourceOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-02-08T21:17:15.009668Z",
      "updateTime": "2023-02-08T21:17:15.009668Z"
    }
  }
}
```

<br />

## 使用持續性資源建立管線執行

如要建立管線工作，您必須先建立管線規格。管線規格是將編譯後的管線定義轉換而成的記憶體內物件。

### 建立管線規格

請按照下列操作說明，建立可用來建立管線執行的記憶體內管線規格：

1. 定義管線並將其編譯為 YAML 檔案。如要進一步瞭解如何定義及編譯管線，請參閱[建立管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。

2. 使用下列程式碼範例，將編譯後的管線 YAML 檔案轉換為記憶體內管線規格。

   ```python
   import yaml
   with open("COMPILED_PIPELINE_PATH", "r") as stream:
     try:
       pipeline_spec = yaml.safe_load(stream)
       print(pipeline_spec)
     except yaml.YAMLError as exc:
       print(exc)
   ```

   請將 <var translate="no">COMPILED_PIPELINE_PATH</var> 替換為編譯後管線 YAML 檔案的本機路徑。

### 建立管線執行

請使用下列 Python 程式碼範例，建立使用持續性資源的管線執行：

```python
# Import aiplatform and the appropriate API version v1beta1
from google.cloud import aiplatform, aiplatform_v1beta1
from google.cloud.aiplatform_v1beta1.types import pipeline_job as pipeline_job_types

# Initialize the Vertex SDK using PROJECT_ID and LOCATION
aiplatform.init(project='PROJECT_ID', location='LOCATION')

# Create the API Endpoint
client_options = {
    "api_endpoint": f"LOCATION-aiplatform.googleapis.com"
}

# Initialize the PipeLineServiceClient
client = aiplatform_v1beta1.PipelineServiceClient(client_options=client_options)

# Construct the runtime detail
pr_runtime_detail = pipeline_job_types.PipelineJob.RuntimeConfig.PersistentResourceRuntimeDetail(
    persistent_resource_name=(
        f"projects/PROJECT_NUMBER/"
        f"locations/LOCATION/"
        f"persistentResources/PERSISTENT_RESOURCE_ID"
    ),
    task_resource_unavailable_wait_time_ms=WAIT_TIME,
    task_resource_unavailable_timeout_behavior='TIMEOUT_BEHAVIOR',
)

# Construct the default runtime configuration block
default_runtime = pipeline_job_types.PipelineJob.RuntimeConfig.DefaultRuntime(
    persistent_resource_runtime_detail=pr_runtime_detail
)

# Construct the main runtime configuration
runtime_config = pipeline_job_types.PipelineJob.RuntimeConfig(
    gcs_output_directory='PIPELINE_ROOT',
    parameter_values={
        'project_id': 'PROJECT_ID'
    },
    default_runtime=default_runtime
)

# Construct the pipeline job object
pipeline_job = pipeline_job_types.PipelineJob(
    display_name='PIPELINE_DISPLAY_NAME',
    pipeline_spec=PIPELINE_SPEC,
    runtime_config=runtime_config,
)

# Construct the request
parent_path = f"projects/PROJECT_ID/locations/LOCATION"
request = aiplatform_v1beta1.CreatePipelineJobRequest(
    parent=parent_path,
    pipeline_job=pipeline_job,
)

# Make the API Call to create the pipeline job
response = client.create_pipeline_job(request=request)

# Construct the Google Cloud console link
job_id = response.name.split('/')[-1]
console_link = (
    f"https://console.cloud.google.com/agent-platform/locations/LOCATION"
    f"/pipelines/runs/{job_id}"
    f"?project=PROJECT_ID"
)

# Print the Google Cloud console link to the pipeline run
print(f"View Pipeline Run in Google Cloud console: {console_link}")
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：管線執行所在的 Google Cloud 專案。

- <var translate="no">LOCATION</var>: 管線執行所在的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱
  [Gemini Enterprise Agent Platform 地點指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
  如果您未設定這個參數，Agent Platform Pipelines 會使用 `aiplatform.init` 中設定的預設位置。

- <var translate="no">PERSISTENT_RESOURCE_ID</var>：您建立的持續性資源 ID。

- <var translate="no">PROJECT_NUMBER</var>: 您的 Google Cloud 專案編號。這與專案 ID 不同。您可以在 Google Cloud 控制台的 [專案設定](https://console.cloud.google.com/iam-admin/settings) 頁面中找到專案編號。

- <var translate="no">COMPILED_PIPELINE_PATH</var>: 編譯後管線 YAML 檔案的路徑，可以是本機路徑或 Cloud Storage URI。

- <var translate="no">WAIT_TIME</var>：持續性資源無法使用時要等待的時間（以毫秒為單位）。

- <var translate="no">TIMEOUT_BEHAVIOR</var>: 如果超出 <var translate="no">WAIT_TIME</var>，管線工作的備援行為。可能的值包括下列項目：

  - `FAIL` 超出等待時間後，管線工作會失敗。

  - `FALL_BACK_TO_ON_DEMAND` 管線工作會繼續使用預設的 Gemini Enterprise Agent Platform 訓練資源執行，而不使用持續性資源。

- <var translate="no">PIPELINE_ROOT</var>: 用來儲存管線執行成品的 Cloud Storage URI 路徑。

- <var translate="no">PIPELINE_DISPLAY_NAME</var>：管線執行的名稱。顯示名稱長度上限為 128 個 UTF-8 字元。

- <var translate="no">PIPELINE_SPEC</var>: 您在[建立管線規格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/persistent-resources.md.txt#create-spec)中建立的管線規格。

## 後續步驟

- 瞭解如何[執行管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)。