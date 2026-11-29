---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_update_notebook_runtime_template"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `colab_enterprise_update_notebook_runtime_template`

更新 Colab Enterprise 執行階段範本。使用此工具可修改現有執行階段範本的設定。格式：'projects/{project_id}/locations/{region}/notebookRuntimeTemplates/{notebook_runtime_template_id}'。重要事項：{region} 請使用目前內容中指定的區域。如果未指定區域，請提示使用者提供一個區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `colab_enterprise_update_notebook_runtime_template` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "colab_enterprise_update_notebook_runtime_template", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`NotebookService.UpdateNotebookRuntimeTemplate` 的請求訊息。

### UpdateNotebookRuntimeTemplateRequest

| JSON 表示法 |
|---|
| ``` { "notebookRuntimeTemplate": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookRuntimeTemplate`) }, "updateMask": string } ``` |

| 欄位 ||
|---|---|
| `notebookRuntimeTemplate` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookRuntimeTemplate`)`` 必填。要更新的 NotebookRuntimeTemplate。 |
| `updateMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩適用於此資源。如要瞭解 `FieldMask` 的定義，請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。輸入格式：`{paths: "${updated_field}"}` 可更新的欄位：- `encryption_spec.kms_key_name` - `display_name` - `software_config.post_startup_script_config.post_startup_script` - `software_config.post_startup_script_config.post_startup_script_url` - `software_config.post_startup_script_config.post_startup_script_behavior` - `software_config.env` - `software_config.colab_image.release_name` - `software_config.custom_container_config.image_uri` 這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。 |

### NotebookRuntimeTemplate

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "isDefault": boolean, "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`) }, "dataPersistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`) }, "serviceAccount": string, "etag": string, "labels": { string: string, ... }, "idleShutdownConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookIdleShutdownConfig`) }, "eucConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookEucConfig`) }, "createTime": string, "updateTime": string, "notebookRuntimeType": enum (`NotebookRuntimeType`), "shieldedVmConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ShieldedVmConfig`) }, "networkTags": [ string ], "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "softwareConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookSoftwareConfig`) } } ``` |

| 欄位 ||
|---|---|
| `name` | `string` NotebookRuntimeTemplate 的資源名稱。 |
| `displayName` | `string` 必填。NotebookRuntimeTemplate 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `description` | `string` NotebookRuntimeTemplate 的說明。 |
| `isDefault (deprecated)` | `boolean` > [!WARNING] > 此項目已淘汰！僅供輸出。已淘汰：此欄位沒有任何作用。請改用 notebook_runtime_type = 'ONE_CLICK'。未指定時要使用的預設範本。 |
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`)`` 選填。不可變更。範本的單一機器規格。 |
| `dataPersistentDiskSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`)`` 選填。附加至執行階段做為資料磁碟儲存空間的 \[persistent disk\]\[https://cloud.google.com/compute/docs/disks/persistent-disks\] 規格。 |
| `networkSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`)`` 選填。網路規格。 |
| `serviceAccount (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！已淘汰：此欄位會被忽略，改由「Agent Platform Notebook Service Account」（[service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com](mailto:service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com)）做為執行階段工作負載的身分。詳情請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account>。對於 NotebookExecutionJob，請改用 NotebookExecutionJob.service_account。執行階段工作負載執行時所用的服務帳戶。您可以在同一專案中使用任何服務帳戶，但必須具備服務帳戶使用者權限才能使用執行個體。如果未指定，則使用 [Compute Engine 預設服務帳戶](https://cloud.google.com/compute/docs/access/service-accounts#default_service_account)。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理 NotebookRuntimeTemplate。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。含有 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `idleShutdownConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookIdleShutdownConfig`)`` NotebookRuntimeTemplate 的閒置關機設定。只有在啟用閒置關機時，才會設定此設定。 |
| `eucConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookEucConfig`)`` NotebookRuntimeTemplate 的 EUC 設定。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntimeTemplate 的建立時間戳記。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntimeTemplate 最近一次更新的時間戳記。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `notebookRuntimeType` | ``enum (`NotebookRuntimeType`)`` 選填。不可變更。筆記本執行階段範本的類型。 |
| `shieldedVmConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ShieldedVmConfig`)`` 選填。不可變更。執行階段 Shielded VM 規格。 |
| `networkTags[]` | `string` 選填。要新增至執行階段的 Compute Engine 標記（請參閱 [為執行個體加上標記](https://cloud.google.com/vpc/docs/add-remove-network-tags)）。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` 筆記本執行階段的客戶自控加密金鑰規格。 |
| `softwareConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookSoftwareConfig`)`` 選填。筆記本執行階段的筆記本軟體設定。 |

### MachineSpec

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`) } } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 不可變更。機器類型。請參閱 [支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types)、[支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `DeployedModel`，此欄位為選填，預設值為 `n1-standard-2`。對於 `BatchPredictionJob` 或做為 `WorkerPoolSpec` 的一部分，此欄位為必填。 |
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可依 `accelerator_count` 附加至機器的加速器類型。 |
| `acceleratorCount` | `integer` 要附加至機器的加速器數量。對於加速器最佳化機器類型（<https://cloud.google.com/compute/docs/accelerator-optimized-machines>，可將 accelerator_count 設為 1 至 N，適用於具有 N 個 GPU 的機器。如果 accelerator_count 小於或等於 N / 2，Vertex 會將模型的複本共同排程至同一部 VM，以節省成本。舉例來說，如果機器類型為 a3-highgpu-8g，具有 8 個 H100 GPU，可將 accelerator_count 設為 1 至 8。如果 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型複本共同排程至同一部 VM，以節省成本。共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給該 VM 上的複本。舉例來說，可以預期在 8 GPU VM 中要求 2 個 GPU 的共同排程複本，將獲得該 VM 的 25% CPU、記憶體與儲存空間。請注意，此功能與 \[multihost_gpu_node_count\]\[\] 不相容。設定 multihost_gpu_node_count 時，將不會啟用共同排程。 |
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定時，要求的加速器會分割成較小的 GPU 分割區。舉例來說，如果要求 8 個 NVIDIA A100 GPU 單元，且 gpu_partition_size="1g.10gb"，服務會建立 8 \* 7 = 56 個已分割的 MIG 執行個體。分割區大小必須是要求的加速器支援的值。如需可用的分割區大小，請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions)。如果已設定，accelerator_count 應設為 1。 |
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 提供的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。 |
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何使用預留資源的設定。 |

### ReservationAffinity

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| 欄位 ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預留親和性類型。 |
| `key` | `string` 選填。對應於預留資源的標籤鍵。若要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 做為鍵，並指定您的預留名稱做為其值。 |
| `values[]` | `string` 選填。對應於預留資源的標籤值。必須是預留或預留區塊的完整資源名稱。 |

### PersistentDiskSpec

| JSON 表示法 |
|---|
| ``` { "diskType": string, "diskSizeGb": string } ``` |

| 欄位 ||
|---|---|
| `diskType` | `string` 磁碟類型（預設為 "pd-standard"）。有效值："pd-ssd"（Persistent Disk 固態硬碟）、"pd-standard"（Persistent Disk 傳統硬碟）、"pd-balanced"（平衡式 Persistent Disk）、"pd-extreme"（極致 Persistent Disk） |
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 磁碟大小（以 GB 計，預設為 100GB）。 |

### NetworkSpec

| JSON 表示法 |
|---|
| ``` { "enableInternetAccess": boolean, "network": string, "subnetwork": string } ``` |

| 欄位 ||
|---|---|
| `enableInternetAccess` | `boolean` 是否啟用公開網際網路存取。預設為 false。 |
| `network` | `string` Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) 的完整名稱 |
| `subnetwork` | `string` 此執行個體所在子網路的名稱。格式：`projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### NotebookIdleShutdownConfig

| JSON 表示法 |
|---|
| ``` { "idleTimeout": string, "idleShutdownDisabled": boolean } ``` |

| 欄位 ||
|---|---|
| `idleTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 必填。持續時間精確到秒。在 Notebook 中，閒置逾時精確到分鐘，因此 idle_timeout（秒）的範圍為：10 \* 60 \~ 1440 \* 60。以秒表示的持續時間，最多可有九位小數位數，並以 '`s`' 結尾。範例：`"3.5s"`。 |
| `idleShutdownDisabled` | `boolean` 是否已在此 NotebookRuntimeTemplate 中停用閒置關機。 |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### NotebookEucConfig

| JSON 表示法 |
|---|
| ``` { "eucDisabled": boolean, "bypassActasCheck": boolean } ``` |

| 欄位 ||
|---|---|
| `eucDisabled` | `boolean` 僅供輸入。是否已在此 NotebookRuntimeTemplate 中停用 EUC。在 proto3 中，布林值的預設值為 false。因此，依預設，NotebookRuntimeTemplate 會啟用 EUC。 |
| `bypassActasCheck` | `boolean` 僅供輸出。是否略過附加至 VM 的服務帳戶的 ActAs 檢查。若為 false，我們需要對預設 Compute Engine 服務帳戶進行 ActAs 檢查。建立 Runtime 時，系統會使用預設 Compute Engine 服務帳戶配置 VM。任何要求使用此 Runtime 的使用者，都需要具備對此 SA 的服務帳戶使用者（ActAs）權限。若為 true，Runtime 擁有者正在使用 EUC，不需要上述權限，因為 VM 不再使用預設 Compute Engine SA，而是使用 P4SA。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### ShieldedVmConfig

| JSON 表示法 |
|---|
| ``` { "enableSecureBoot": boolean } ``` |

| 欄位 ||
|---|---|
| `enableSecureBoot` | `boolean` 定義執行個體是否已啟用 [Secure Boot](https://cloud.google.com/compute/shielded-vm/docs/shielded-vm#secure-boot)。Secure Boot 會驗證所有開機元件的數位簽章，並在簽章驗證失敗時停止開機程序，有助於確保系統僅執行正版軟體。 |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### NotebookSoftwareConfig

| JSON 表示法 |
|---|
| ``` { "env": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EnvVar`) } ], "postStartupScriptConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PostStartupScriptConfig`) }, // Union field `runtime_image` can be only one of the following: "colabImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ColabImage`) } // End of list of possible types for union field `runtime_image`. } ``` |

| 欄位 ||
|---|---|
| `env[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EnvVar`)`` 選填。要傳遞至容器的環境變數。上限為 100 個。 |
| `postStartupScriptConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PostStartupScriptConfig`)`` 選填。啟動後指令碼設定。 |
| Union field `runtime_image`。`runtime_image` 只能是下列其中一項： ||
| `colabImage` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ColabImage`)`` 選填。Google 代管的 NotebookRuntime colab 映像檔。 |

### ColabImage

| JSON 表示法 |
|---|
| ``` { "releaseName": string, "description": string } ``` |

| 欄位 ||
|---|---|
| `releaseName` | `string` 選填。NotebookRuntime Colab 映像檔的版本名稱，例如 "py310"。如果未指定，預設為最新版本。 |
| `description` | `string` 僅供輸出。由系統填入的指定 colab 映像檔版本的易讀說明。範例："Python 3.10"、"Latest - current Python 3.11" |

### EnvVar

| JSON 表示法 |
|---|
| ``` { "name": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。環境變數的名稱。必須是有效的 C 識別碼。 |
| `value` | `string` 必填。參照 $(VAR_NAME) 的變數會使用容器中先前定義的環境變數，以及任何服務環境變數進行展開。如果無法解析變數，輸入字串中的參照將維持不變。$(VAR_NAME) 語法可以使用雙 $$ 逸出，例如：$$(VAR_NAME)。逸出的參照一律不會展開，無論變數是否存在。 |

### PostStartupScriptConfig

| JSON 表示法 |
|---|
| ``` { "postStartupScript": string, "postStartupScriptUrl": string, "postStartupScriptBehavior": enum (`PostStartupScriptBehavior`) } ``` |

| 欄位 ||
|---|---|
| `postStartupScript` | `string` 選填。執行階段啟動後要執行的啟動後指令碼。 |
| `postStartupScriptUrl` | `string` 選填。要下載的啟動後指令碼網址。範例：`gs://bucket/script.sh` |
| `postStartupScriptBehavior` | ``enum (`PostStartupScriptBehavior`)`` 選填。定義下載與執行行為的啟動後指令碼行為。 |

### FieldMask

| JSON 表示法 |
|---|
| ``` { "paths": [ string ] } ``` |

| 欄位 ||
|---|---|
| `paths[]` | `string` 欄位遮罩路徑的集合。 |

## 輸出結構描述

一種範本，用於指定執行階段設定，例如機器類型、執行階段版本、網路設定等。可從執行階段範本建立多個執行階段。

### NotebookRuntimeTemplate

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "isDefault": boolean, "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`) }, "dataPersistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`) }, "serviceAccount": string, "etag": string, "labels": { string: string, ... }, "idleShutdownConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookIdleShutdownConfig`) }, "eucConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookEucConfig`) }, "createTime": string, "updateTime": string, "notebookRuntimeType": enum (`NotebookRuntimeType`), "shieldedVmConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ShieldedVmConfig`) }, "networkTags": [ string ], "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "softwareConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookSoftwareConfig`) } } ``` |

| 欄位 ||
|---|---|
| `name` | `string` NotebookRuntimeTemplate 的資源名稱。 |
| `displayName` | `string` 必填。NotebookRuntimeTemplate 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `description` | `string` NotebookRuntimeTemplate 的說明。 |
| `isDefault (deprecated)` | `boolean` > [!WARNING] > 此項目已淘汰！僅供輸出。已淘汰：此欄位沒有任何作用。請改用 notebook_runtime_type = 'ONE_CLICK'。未指定時要使用的預設範本。 |
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`)`` 選填。不可變更。範本的單一機器規格。 |
| `dataPersistentDiskSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`)`` 選填。附加至執行階段做為資料磁碟儲存空間的 \[persistent disk\]\[https://cloud.google.com/compute/docs/disks/persistent-disks\] 規格。 |
| `networkSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`)`` 選填。網路規格。 |
| `serviceAccount (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！已淘汰：此欄位會被忽略，改由「Agent Platform Notebook Service Account」（[service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com](mailto:service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com)）做為執行階段工作負載的身分。詳情請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account>。對於 NotebookExecutionJob，請改用 NotebookExecutionJob.service_account。執行階段工作負載執行時所用的服務帳戶。您可以在同一專案中使用任何服務帳戶，但必須具備服務帳戶使用者權限才能使用執行個體。如果未指定，則使用 [Compute Engine 預設服務帳戶](https://cloud.google.com/compute/docs/access/service-accounts#default_service_account)。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理 NotebookRuntimeTemplate。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。含有 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `idleShutdownConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookIdleShutdownConfig`)`` NotebookRuntimeTemplate 的閒置關機設定。只有在啟用閒置關機時，才會設定此設定。 |
| `eucConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookEucConfig`)`` NotebookRuntimeTemplate 的 EUC 設定。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntimeTemplate 的建立時間戳記。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntimeTemplate 最近一次更新的時間戳記。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `notebookRuntimeType` | ``enum (`NotebookRuntimeType`)`` 選填。不可變更。筆記本執行階段範本的類型。 |
| `shieldedVmConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ShieldedVmConfig`)`` 選填。不可變更。執行階段 Shielded VM 規格。 |
| `networkTags[]` | `string` 選填。要新增至執行階段的 Compute Engine 標記（請參閱 [為執行個體加上標記](https://cloud.google.com/vpc/docs/add-remove-network-tags)）。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` 筆記本執行階段的客戶自控加密金鑰規格。 |
| `softwareConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookSoftwareConfig`)`` 選填。筆記本執行階段的筆記本軟體設定。 |

### MachineSpec

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`) } } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 不可變更。機器類型。請參閱 [支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types)、[支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `DeployedModel`，此欄位為選填，預設值為 `n1-standard-2`。對於 `BatchPredictionJob` 或做為 `WorkerPoolSpec` 的一部分，此欄位為必填。 |
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可依 `accelerator_count` 附加至機器的加速器類型。 |
| `acceleratorCount` | `integer` 要附加至機器的加速器數量。對於加速器最佳化機器類型（<https://cloud.google.com/compute/docs/accelerator-optimized-machines>，可將 accelerator_count 設為 1 至 N，適用於具有 N 個 GPU 的機器。如果 accelerator_count 小於或等於 N / 2，Vertex 會將模型的複本共同排程至同一部 VM，以節省成本。舉例來說，如果機器類型為 a3-highgpu-8g，具有 8 個 H100 GPU，可將 accelerator_count 設為 1 至 8。如果 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型複本共同排程至同一部 VM，以節省成本。共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給該 VM 上的複本。舉例來說，可以預期在 8 GPU VM 中要求 2 個 GPU 的共同排程複本，將獲得該 VM 的 25% CPU、記憶體與儲存空間。請注意，此功能與 \[multihost_gpu_node_count\]\[\] 不相容。設定 multihost_gpu_node_count 時，將不會啟用共同排程。 |
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定時，要求的加速器會分割成較小的 GPU 分割區。舉例來說，如果要求 8 個 NVIDIA A100 GPU 單元，且 gpu_partition_size="1g.10gb"，服務會建立 8 \* 7 = 56 個已分割的 MIG 執行個體。分割區大小必須是要求的加速器支援的值。如需可用的分割區大小，請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions)。如果已設定，accelerator_count 應設為 1。 |
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 提供的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。 |
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何使用預留資源的設定。 |

### ReservationAffinity

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| 欄位 ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預留親和性類型。 |
| `key` | `string` 選填。對應於預留資源的標籤鍵。若要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 做為鍵，並指定您的預留名稱做為其值。 |
| `values[]` | `string` 選填。對應於預留資源的標籤值。必須是預留或預留區塊的完整資源名稱。 |

### PersistentDiskSpec

| JSON 表示法 |
|---|
| ``` { "diskType": string, "diskSizeGb": string } ``` |

| 欄位 ||
|---|---|
| `diskType` | `string` 磁碟類型（預設為 "pd-standard"）。有效值："pd-ssd"（Persistent Disk 固態硬碟）、"pd-standard"（Persistent Disk 傳統硬碟）、"pd-balanced"（平衡式 Persistent Disk）、"pd-extreme"（極致 Persistent Disk） |
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 磁碟大小（以 GB 計，預設為 100GB）。 |

### NetworkSpec

| JSON 表示法 |
|---|
| ``` { "enableInternetAccess": boolean, "network": string, "subnetwork": string } ``` |

| 欄位 ||
|---|---|
| `enableInternetAccess` | `boolean` 是否啟用公開網際網路存取。預設為 false。 |
| `network` | `string` Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) 的完整名稱 |
| `subnetwork` | `string` 此執行個體所在子網路的名稱。格式：`projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### NotebookIdleShutdownConfig

| JSON 表示法 |
|---|
| ``` { "idleTimeout": string, "idleShutdownDisabled": boolean } ``` |

| 欄位 ||
|---|---|
| `idleTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 必填。持續時間精確到秒。在 Notebook 中，閒置逾時精確到分鐘，因此 idle_timeout（秒）的範圍為：10 \* 60 \~ 1440 \* 60。以秒表示的持續時間，最多可有九位小數位數，並以 '`s`' 結尾。範例：`"3.5s"`。 |
| `idleShutdownDisabled` | `boolean` 是否已在此 NotebookRuntimeTemplate 中停用閒置關機。 |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### NotebookEucConfig

| JSON 表示法 |
|---|
| ``` { "eucDisabled": boolean, "bypassActasCheck": boolean } ``` |

| 欄位 ||
|---|---|
| `eucDisabled` | `boolean` 僅供輸入。是否已在此 NotebookRuntimeTemplate 中停用 EUC。在 proto3 中，布林值的預設值為 false。因此，依預設，NotebookRuntimeTemplate 會啟用 EUC。 |
| `bypassActasCheck` | `boolean` 僅供輸出。是否略過附加至 VM 的服務帳戶的 ActAs 檢查。若為 false，我們需要對預設 Compute Engine 服務帳戶進行 ActAs 檢查。建立 Runtime 時，系統會使用預設 Compute Engine 服務帳戶配置 VM。任何要求使用此 Runtime 的使用者，都需要具備對此 SA 的服務帳戶使用者（ActAs）權限。若為 true，Runtime 擁有者正在使用 EUC，不需要上述權限，因為 VM 不再使用預設 Compute Engine SA，而是使用 P4SA。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### ShieldedVmConfig

| JSON 表示法 |
|---|
| ``` { "enableSecureBoot": boolean } ``` |

| 欄位 ||
|---|---|
| `enableSecureBoot` | `boolean` 定義執行個體是否已啟用 [Secure Boot](https://cloud.google.com/compute/shielded-vm/docs/shielded-vm#secure-boot)。Secure Boot 會驗證所有開機元件的數位簽章，並在簽章驗證失敗時停止開機程序，有助於確保系統僅執行正版軟體。 |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### NotebookSoftwareConfig

| JSON 表示法 |
|---|
| ``` { "env": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EnvVar`) } ], "postStartupScriptConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PostStartupScriptConfig`) }, // Union field `runtime_image` can be only one of the following: "colabImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ColabImage`) } // End of list of possible types for union field `runtime_image`. } ``` |

| 欄位 ||
|---|---|
| `env[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EnvVar`)`` 選填。要傳遞至容器的環境變數。上限為 100 個。 |
| `postStartupScriptConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PostStartupScriptConfig`)`` 選填。啟動後指令碼設定。 |
| Union field `runtime_image`。`runtime_image` 只能是下列其中一項： ||
| `colabImage` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ColabImage`)`` 選填。Google 代管的 NotebookRuntime colab 映像檔。 |

### ColabImage

| JSON 表示法 |
|---|
| ``` { "releaseName": string, "description": string } ``` |

| 欄位 ||
|---|---|
| `releaseName` | `string` 選填。NotebookRuntime Colab 映像檔的版本名稱，例如 "py310"。如果未指定，預設為最新版本。 |
| `description` | `string` 僅供輸出。由系統填入的指定 colab 映像檔版本的易讀說明。範例："Python 3.10"、"Latest - current Python 3.11" |

### EnvVar

| JSON 表示法 |
|---|
| ``` { "name": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。環境變數的名稱。必須是有效的 C 識別碼。 |
| `value` | `string` 必填。參照 $(VAR_NAME) 的變數會使用容器中先前定義的環境變數，以及任何服務環境變數進行展開。如果無法解析變數，輸入字串中的參照將維持不變。$(VAR_NAME) 語法可以使用雙 $$ 逸出，例如：$$(VAR_NAME)。逸出的參照一律不會展開，無論變數是否存在。 |

### PostStartupScriptConfig

| JSON 表示法 |
|---|
| ``` { "postStartupScript": string, "postStartupScriptUrl": string, "postStartupScriptBehavior": enum (`PostStartupScriptBehavior`) } ``` |

| 欄位 ||
|---|---|
| `postStartupScript` | `string` 選填。執行階段啟動後要執行的啟動後指令碼。 |
| `postStartupScriptUrl` | `string` 選填。要下載的啟動後指令碼網址。範例：`gs://bucket/script.sh` |
| `postStartupScriptBehavior` | ``enum (`PostStartupScriptBehavior`)`` 選填。定義下載與執行行為的啟動後指令碼行為。 |

### 工具註解

Destructive Hint: ✅ \| Idempotent Hint: ✅ \| Read Only Hint: ❌ \| Open World Hint: ❌