---
title: "建立持續性資源"
original_title: "Create a persistent resource"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-create"
lastmod: "2026-11-20T00:25:30+00:00"
---

建立持續性資源時，訓練服務會先根據您提供的規格，從 Compute Engine 資源集區中尋找資源，然後為您佈建長期執行的叢集。本頁說明如何使用 Google Cloud 控制台、Google Cloud CLI 與 REST API，建立持續性資源以執行無伺服器訓練工作。

## 必要角色


若要取得建立持續性資源所需的權限，

請要求管理員授予您專案的
[Agent Platform Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.admin) (`roles/aiplatform.admin`) IAM 角色。


如需授予角色的詳細資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


此預先定義角色包含
`aiplatform.persistentResources.create`
權限，
這是建立持續性資源所需的權限。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得此權限。

## 建立持續性資源

選取下列其中一個分頁，查看建立持續性資源的操作說明。

### Console

如要使用 Google Cloud 控制台建立持續性資源，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 **Persistent resources** 頁面。

   [前往 Persistent resources](https://console.cloud.google.com/agent-platform/training/persistent-resources)
2. 按一下 **Create cluster**。

3. 依下列方式設定叢集：

   - **Name：** 輸入叢集的名稱。
   - **Description：**（選用）輸入叢集的說明。
   - **Region：** 選取要建立叢集的區域。
4. 按一下 **Continue**。

5. 依下列方式設定叢集的運算資源：

   1. 按一下 **Worker pool 1**。
   2. 選取要使用的機器系列的分頁，並依下列方式設定工作站集區：

      ### General purpose

      通用 VM 可為各種工作負載提供最佳的價格效能比。
      - **Series：** 選取機器系列。
      - **Machine type：** 選取機器類型。
      - **Disk type：** 選取 **Standard disk** 或 **SSD disk**。
      - **Disk size：** 輸入所需磁碟的大小。
      - **Minimum replica count：** 輸入工作站集區中要保留的複本數量下限。
      - **Maximum replica count：**（選用）輸入工作站集區中允許的複本數量上限。如果指定此值，工作站集區會視需要自動將複本數量擴充至設定的複本數量上限。

      ### Compute optimized

      運算最佳化 VM 可提供每核心最高的效能，並針對運算密集型工作負載進行最佳化。
      - **Series：** 選取機器系列。
      - **Machine type：** 選取機器類型。
      - **Disk type：** 選取 **Standard disk** 或 **SSD disk**。
      - **Disk size：** 輸入所需磁碟的大小。
      - **Minimum replica count：** 輸入工作站集區中要保留的複本數量下限。
      - **Maximum replica count：**（選用）輸入工作站集區中允許的複本數量上限。如果指定此值，工作站集區會視需要自動將複本數量擴充至設定的複本數量上限。

      ### Memory optimized

      記憶體最佳化 VM 適用於記憶體密集型工作負載，與其他機器系列相比，每核心提供更多記憶體，最高可達 12 TB 記憶體。
      - **Series：** 選取機器系列。
      - **Machine type：** 選取機器類型。
      - **Disk type：** 選取 **Standard disk** 或 **SSD disk**。
      - **Disk size：** 輸入所需磁碟的大小。
      - **Minimum replica count：** 輸入工作站集區中要保留的複本數量下限。
      - **Maximum replica count：**（選用）輸入工作站集區中允許的複本數量上限。如果指定此值，工作站集區會視需要自動將複本數量擴充至設定的複本數量上限。

      ### GPUs

      這些加速器最佳化 VM 適用於大規模平行化的 Compute Unified Device Architecture (CUDA) 運算工作負載，例如機器學習 (ML) 與高效能運算 (HPC)。此系列是需要 GPU 的工作負載的最佳選擇。
      - **GPU type：** 選取要使用的 GPU 類型。
      - **Number of GPUs：** 輸入要使用的 GPU 數量。
      - **Series：** 選取機器系列。
      - **Machine type：** 選取機器類型。
      - **Disk type：** 選取 **Standard disk** 或 **SSD disk**。
      - **Disk size：** 輸入所需磁碟的大小。
      - **Minimum replica count：** 輸入工作站集區中要保留的複本數量下限。
      - **Maximum replica count：**（選用）輸入工作站集區中允許的複本數量上限。如果指定此值，工作站集區會視需要自動將複本數量擴充至設定的複本數量上限。
   3. 按一下 **Done**。

   4. （選用）如要新增其他工作站集區，請按一下 **Add worker pool**。

6. 按一下 **Create**。


### gcloud

持續性資源可以有一或多個資源集區。如要在持續性資源中建立多個資源集區，請指定多個
`--resource-pool-spec` 旗標。

每個資源集區可以啟用或停用自動調度資源。如要啟用自動調度資源，請指定 `min_replica_count` 與
`max_replica_count`。

您可以將所有資源集區設定指定為指令列的一部分，或使用 `--config` 旗標指定包含這些設定的 YAML 檔案路徑。


在使用下列任何指令資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：要建立持續性資源的 Google Cloud 專案的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要建立持續性資源的區域。如需支援的區域清單，請參閱[功能可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var class="edit" scope="PERSISTENT_RESOURCE_ID" translate="no">PERSISTENT_RESOURCE_ID</var>：持續性資源的 ID。
- <var class="edit" scope="DISPLAY_NAME" translate="no">DISPLAY_NAME</var>：（選用）持續性資源的顯示名稱。
- <var class="edit" scope="MACHINE_TYPE" translate="no">MACHINE_TYPE</var>：要使用的 VM 類型。如需支援的 VM 清單，請參閱[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。此欄位對應於 `ResourcePool` API 訊息中的 `machineSpec.machineType` 欄位。
- <var class="edit" scope="ACCELERATOR_TYPE" translate="no">ACCELERATOR_TYPE</var>：（選用）要附加至資源集區中每部 VM 的 GPU 類型。如需支援的 GPU 清單，請參閱 [GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#specifying_gpus)。此欄位對應於 `ResourcePool` API 訊息中的 `machineSpec.acceleratorType` 欄位。
- <var class="edit" scope="ACCELERATOR_COUNT" translate="no">ACCELERATOR_COUNT</var>：（選用）要附加至資源集區中每部 VM 的 GPU 數量。預設值為 `1`。此欄位對應於 `ResourcePool` API 訊息中的 `machineSpec.acceleratorCount` 欄位。
- <var class="edit" scope="REPLICA_COUNT" translate="no">REPLICA_COUNT</var>：建立此資源集區時要建立的複本數量。此欄位對應於 `ResourcePool` API 訊息中的 `replicaCount` 欄位。如果您未指定 <var translate="no">MIN_REPLICA_COUNT</var> 與 <var translate="no">MAX_REPLICA_COUNT</var>，則必須提供此欄位。
- <var class="edit" scope="MIN_REPLICA_COUNT" translate="no">MIN_REPLICA_COUNT</var>：（選用）自動調度資源可為此資源集區縮減至的複本數量下限。必須同時提供 <var translate="no">MIN_REPLICA_COUNT</var> 與 <var translate="no">MAX_REPLICA_COUNT</var>，才能為此資源集區啟用自動調度資源。
- <var class="edit" scope="MAX_REPLICA_COUNT" translate="no">MAX_REPLICA_COUNT</var>：（選用）自動調度資源可為此資源集區擴充至的複本數量上限。必須同時提供 <var translate="no">MIN_REPLICA_COUNT</var> 與 <var translate="no">MAX_REPLICA_COUNT</var>，才能為此資源集區啟用自動調度資源。
- <var class="edit" scope="BOOT_DISK_TYPE" translate="no">BOOT_DISK_TYPE</var>：（選用）要用於資源集區中每部 VM 開機磁碟的磁碟類型。此欄位對應於 `ResourcePool` API 訊息中的 `diskSpec.bootDiskType` 欄位。可接受的值包括下列項目：
  - `pd-standard` (default)
  - `pd-ssd`
- <var class="edit" scope="BOOT_DISK_SIZE_GB" translate="no">BOOT_DISK_SIZE_GB</var>：（選用）資源集區中每部 VM 開機磁碟的磁碟大小（以 GiB 為單位）。可接受的值為 `100`（預設）至 `64000`。此欄位對應於 `ResourcePool` API 訊息中的 `diskSpec.bootDiskSizeGb` 欄位。
- <var class="edit" scope="CONFIG" translate="no">CONFIG</var>：持續性資源 YAML 設定檔的路徑。此檔案應包含 ResourcePool 清單。如果在設定檔與指令列引數中同時指定某個選項，指令列引數會覆寫設定檔。請注意，含有底線的金鑰無效。

  YAML 設定檔範例：

  ```
  resourcePoolSpecs:
    machineSpec:
      machineType: n1-standard-4
    replicaCount: 1
      
  ```


執行

下列

指令：

#### Linux, macOS, or Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources create \
    --persistent-resource-id=PERSISTENT_RESOURCE_ID \
    --display-name=DISPLAY_NAME \
    --project=PROJECT_ID \
    --region=LOCATION \
    --resource-pool-spec="replica-count=REPLICA_COUNT,min-replica-count=MIN_REPLICA_COUNT,max-replica-count=MAX_REPLICA_COUNT,machine-type=MACHINE_TYPE,accelerator-type=ACCELERATOR_TYPE,accelerator-count=ACCELERATOR_COUNT,disk-type=BOOT_DISK_TYPE,disk-size=BOOT_DISK_SIZE_GB"
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources create `
    --persistent-resource-id=PERSISTENT_RESOURCE_ID `
    --display-name=DISPLAY_NAME `
    --project=PROJECT_ID `
    --region=LOCATION `
    --resource-pool-spec="replica-count=REPLICA_COUNT,min-replica-count=MIN_REPLICA_COUNT,max-replica-count=MAX_REPLICA_COUNT,machine-type=MACHINE_TYPE,accelerator-type=ACCELERATOR_TYPE,accelerator-count=ACCELERATOR_COUNT,disk-type=BOOT_DISK_TYPE,disk-size=BOOT_DISK_SIZE_GB"
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources create ^
    --persistent-resource-id=PERSISTENT_RESOURCE_ID ^
    --display-name=DISPLAY_NAME ^
    --project=PROJECT_ID ^
    --region=LOCATION ^
    --resource-pool-spec="replica-count=REPLICA_COUNT,min-replica-count=MIN_REPLICA_COUNT,max-replica-count=MAX_REPLICA_COUNT,machine-type=MACHINE_TYPE,accelerator-type=ACCELERATOR_TYPE,accelerator-count=ACCELERATOR_COUNT,disk-type=BOOT_DISK_TYPE,disk-size=BOOT_DISK_SIZE_GB"
```

您應該會收到類似下列的回應：

```
Using endpoint [https://us-central1-aiplatform.googleapis.com/]
Operation to create PersistentResource [projects/123456789012/locations/us-central1/persistentResources/mypersistentresource/operations/1234567890123456789] is submitted successfully.

You may view the status of your PersistentResource create operation with the command

  $ gcloud ai operations describe projects/sample-project/locations/us-central1/operations/1234567890123456789
```

`gcloud` 指令範例：

```
gcloud ai persistent-resources create \
    --persistent-resource-id=my-persistent-resource \
    --region=us-central1 \
    --resource-pool-spec="min-replica-count=4,max-replica-count=12,machine-type=n1-highmem-2,accelerator-type=NVIDIA_TESLA_T4,accelerator-count=1,disk-type=pd-standard,disk-size=200" \
    --resource-pool-spec="replica-count=4,machine-type=n1-standard-4"
```

#### Advanced `gcloud` configurations

如果您想指定上述範例中沒有的設定選項，可以使用 `--config` 旗標指定本機環境中包含
[`persistentResources`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources.md.txt) 欄位的 `config.yaml` 檔案路徑。例如：

```
gcloud ai persistent-resources create \
    --persistent-resource-id=PERSISTENT_RESOURCE_ID \
    --project=PROJECT_ID \
    --region=LOCATION \
    --config=CONFIG
```

### Python


嘗試此範例之前，請依照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定操作說明進行設定。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

如要建立可與管線執行搭配使用的[持續性資源](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.types.PersistentResource.md.txt)，請在建立持續性資源時，將 `ResourceRuntimeSpec` 物件中的 `enable_custom_service_account` 參數設為 `True`。

<br />

```python
from google.cloud.aiplatform.preview import persistent_resource
from google.cloud.aiplatform_v1beta1.types.persistent_resource import ResourcePool
from google.cloud.aiplatform_v1beta1.types.machine_resources import MachineSpec

# Create the persistent resource. This method returns the created resource.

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

# Setting `sync` to `False` makes the method is non-blocking and the resource
# object returned syncs when the method completes.

SYNC=False

if not SYNC:
    my_example_resource.wait()
```

請替換下列項目：

- <var translate="no">PERSISTENT_RESOURCE_ID</var>：持續性資源的專屬使用者定義 ID。必須以字母開頭、以字母或數字結尾，且僅可包含小寫字母、數字與連字號 (-)。
- <var translate="no">DISPLAY_NAME</var>：選用。持續性資源的顯示名稱。
- <var translate="no">MACHINE_TYPE</var>：要使用的虛擬機器 (VM) 類型。如需支援的 VM 清單，請參閱[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。此欄位對應於
- <var translate="no">REPLICA_COUNT</var>：建立此資源集區時要建立的複本數量。

### REST

持續性資源可以有一或多個資源集區
(`machine_spec`)，且每個資源集區可以啟用或停用自動調度資源。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：要建立持續性資源的 Google Cloud 專案的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要建立持續性資源的區域。如需支援的區域清單，請參閱[功能可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var class="edit" scope="PERSISTENT_RESOURCE_ID" translate="no">PERSISTENT_RESOURCE_ID</var>：持續性資源的 ID。
- <var class="edit" scope="DISPLAY_NAME" translate="no">DISPLAY_NAME</var>：（選用）持續性資源的顯示名稱。
- <var class="edit" scope="MACHINE_TYPE" translate="no">MACHINE_TYPE</var>：要使用的 VM 類型。如需支援的 VM 清單，請參閱[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。此欄位對應於 `ResourcePool` API 訊息中的 `machineSpec.machineType` 欄位。
- <var class="edit" scope="ACCELERATOR_TYPE" translate="no">ACCELERATOR_TYPE</var>：（選用）要附加至資源集區中每部 VM 的 GPU 類型。如需支援的 GPU 清單，請參閱 [GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#specifying_gpus)。此欄位對應於 `ResourcePool` API 訊息中的 `machineSpec.acceleratorType` 欄位。
- <var class="edit" scope="ACCELERATOR_COUNT" translate="no">ACCELERATOR_COUNT</var>：（選用）要附加至資源集區中每部 VM 的 GPU 數量。預設值為 `1`。此欄位對應於 `ResourcePool` API 訊息中的 `machineSpec.acceleratorCount` 欄位。
- <var class="edit" scope="REPLICA_COUNT" translate="no">REPLICA_COUNT</var>：建立此資源集區時要建立的複本數量。此欄位對應於 `ResourcePool` API 訊息中的 `replicaCount` 欄位。如果您未指定 <var translate="no">MIN_REPLICA_COUNT</var> 與 <var translate="no">MAX_REPLICA_COUNT</var>，則必須提供此欄位。
- <var class="edit" scope="MIN_REPLICA_COUNT" translate="no">MIN_REPLICA_COUNT</var>：（選用）自動調度資源可為此資源集區縮減至的複本數量下限。必須同時提供 <var translate="no">MIN_REPLICA_COUNT</var> 與 <var translate="no">MAX_REPLICA_COUNT</var>，才能為此資源集區啟用自動調度資源。
- <var class="edit" scope="MAX_REPLICA_COUNT" translate="no">MAX_REPLICA_COUNT</var>：（選用）自動調度資源可為此資源集區擴充至的複本數量上限。必須同時提供 <var translate="no">MIN_REPLICA_COUNT</var> 與 <var translate="no">MAX_REPLICA_COUNT</var>，才能為此資源集區啟用自動調度資源。
- <var class="edit" scope="BOOT_DISK_TYPE" translate="no">BOOT_DISK_TYPE</var>：（選用）要用於資源集區中每部 VM 開機磁碟的磁碟類型。此欄位對應於 `ResourcePool` API 訊息中的 `diskSpec.bootDiskType` 欄位。可接受的值包括下列項目：
  - `pd-standard` (default)
  - `pd-ssd`
- <var class="edit" scope="BOOT_DISK_SIZE_GB" translate="no">BOOT_DISK_SIZE_GB</var>：（選用）資源集區中每部 VM 開機磁碟的磁碟大小（以 GiB 為單位）。可接受的值為 `100`（預設）至 `64000`。此欄位對應於 `ResourcePool` API 訊息中的 `diskSpec.bootDiskSizeGb` 欄位。


HTTP 方法與網址：

```
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources?persistent_resource_id=PERSISTENT_RESOURCE_ID
```


請求 JSON 主體：

```
{
  "display_name": "DISPLAY_NAME",
  "resource_pools": [
    {
      "machine_spec": {
        "machine_type": "MACHINE_TYPE",
        "accelerator_type": "ACCELERATOR_TYPE",
        "accelerator_count": ACCELERATOR_COUNT
      },
      "replica_count": REPLICA_COUNT,
      "autoscaling_spec": {
        "min_replica_count": MIN_REPLICA_COUNT,
        "max_replica_count": MAX_REPLICA_COUNT
      },
      "disk_spec": {
        "boot_disk_type": "BOOT_DISK_TYPE",
        "boot_disk_size_gb": BOOT_DISK_SIZE_GB
      }
    }
  ]
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，使用使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存至名為 `request.json` 的檔案。
在終端機中執行下列指令，即可在目前目錄中建立或覆寫此檔案：

```
cat > request.json << 'EOF'
{
  "display_name": "DISPLAY_NAME",
  "resource_pools": [
    {
      "machine_spec": {
        "machine_type": "MACHINE_TYPE",
        "accelerator_type": "ACCELERATOR_TYPE",
        "accelerator_count": ACCELERATOR_COUNT
      },
      "replica_count": REPLICA_COUNT,
      "autoscaling_spec": {
        "min_replica_count": MIN_REPLICA_COUNT,
        "max_replica_count": MAX_REPLICA_COUNT
      },
      "disk_spec": {
        "boot_disk_type": "BOOT_DISK_TYPE",
        "boot_disk_size_gb": BOOT_DISK_SIZE_GB
      }
    }
  ]
}
EOF
```


接著執行下列指令以傳送 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources?persistent_resource_id=PERSISTENT_RESOURCE_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，使用使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存至名為 `request.json` 的檔案。
在終端機中執行下列指令，即可在目前目錄中建立或覆寫此檔案：

```
@'
{
  "display_name": "DISPLAY_NAME",
  "resource_pools": [
    {
      "machine_spec": {
        "machine_type": "MACHINE_TYPE",
        "accelerator_type": "ACCELERATOR_TYPE",
        "accelerator_count": ACCELERATOR_COUNT
      },
      "replica_count": REPLICA_COUNT,
      "autoscaling_spec": {
        "min_replica_count": MIN_REPLICA_COUNT,
        "max_replica_count": MAX_REPLICA_COUNT
      },
      "disk_spec": {
        "boot_disk_type": "BOOT_DISK_TYPE",
        "boot_disk_size_gb": BOOT_DISK_SIZE_GB
      }
    }
  ]
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


接著執行下列指令以傳送 REST 請求：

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
  "name": "projects/123456789012/locations/us-central1/persistentResources/mypersistentresource/operations/1234567890123456789",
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

### Resource stockout

稀缺資源（例如 A100 GPU）可能發生缺貨，導致在指定區域沒有可用資源時，建立持續性資源失敗。在這種情況下，您可以嘗試減少複本數量、改用不同的加速器類型、在非尖峰時段重試，或嘗試其他區域。

## Shared Responsibility


在 Gemini Enterprise Agent Platform 上保護工作負載的安全是共同責任。雖然 Gemini Enterprise Agent Platform 會定期升級基礎架構設定以解決安全性弱點，但 Gemini Enterprise Agent Platform 不會自動升級您現有的 Gemini Enterprise Agent Platform 上的 Ray 叢集與持續性資源，以免搶佔正在執行的工作負載。因此，您須負責執行下列工作：

1. 定期刪除並重新建立 Gemini Enterprise Agent Platform 上的 Ray 叢集與持續性資源，以使用最新的基礎架構版本。Gemini Enterprise Agent Platform 建議至少每 30 天重新建立一次叢集與持續性資源。
2. 正確設定您使用的任何自訂映像檔。


詳情請參閱[共同責任](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/shared-responsibility.md.txt)。

## What's next

- [在持續性資源上執行訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-train.md.txt)。
- [了解持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-overview.md.txt)。
- [取得持續性資源的相關資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-get.md.txt)。
- [重新啟動持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-reboot.md.txt)。
- [刪除持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-delete.md.txt)。
