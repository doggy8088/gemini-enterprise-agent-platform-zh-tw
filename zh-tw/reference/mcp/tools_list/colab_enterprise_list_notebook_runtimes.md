---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_list_notebook_runtimes"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `colab_enterprise_list_notebook_runtimes`

列出您專案的 Colab Enterprise 執行階段。使用此工具查看現有的執行中或已停止執行階段。格式：'projects/{project_id}/locations/{region}'. 重要事項：{region} 請使用目前內容中指定的區域。如果未指定區域，請提示使用者提供一個區域。請勿使用 'global'。 重要事項：如果傳回的清單為空，表示此位置目前沒有任何執行階段；這並非系統故障。在這種情況下，您應通知使用者，並詢問對方是否要使用 colab_enterprise_create_notebook_runtime 工具建立新的執行階段。

下列範例示範如何使用 `curl` 呼叫 `colab_enterprise_list_notebook_runtimes` MCP 工具。

| Curl Request |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "colab_enterprise_list_notebook_runtimes", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## Input Schema

`NotebookService.ListNotebookRuntimes` 的請求訊息。

### ListNotebookRuntimesRequest

| JSON representation |
|---|
| ``` { "parent": string, "filter": string, "pageSize": integer, "pageToken": string, "readMask": string, "orderBy": string } ``` |

| Fields ||
|---|---|
| `parent` | `string` 必填。列出 NotebookRuntimes 的 Location 資源名稱。 格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 選填。用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。 - `notebookRuntime` 支援 = 與 !=。 `notebookRuntime` 代表 NotebookRuntime ID，也就是 NotebookRuntime `resource name` 的最後一段。 - `displayName` 支援 =、!= 與 regex。 - `notebookRuntimeTemplate` 支援 = 與 !=。 `notebookRuntimeTemplate` 代表 NotebookRuntimeTemplate ID，也就是 NotebookRuntimeTemplate `resource name` 的最後一段。 - `healthState` 支援 = 與 !=。 healthState 列舉：\[HEALTHY, UNHEALTHY, HEALTH_STATE_UNSPECIFIED\]. - `runtimeState` 支援 = 與 !=。 runtimeState 列舉：\[RUNTIME_STATE_UNSPECIFIED, RUNNING, BEING_STARTED, BEING_STOPPED, STOPPED, BEING_UPGRADED, ERROR, INVALID\]. - `runtimeUser` 支援 = 與 !=。 - API 版本僅限 UI： `uiState` 支援 = 與 !=。 uiState 列舉：\[UI_RESOURCE_STATE_UNSPECIFIED, UI_RESOURCE_STATE_BEING_CREATED, UI_RESOURCE_STATE_ACTIVE, UI_RESOURCE_STATE_BEING_DELETED, UI_RESOURCE_STATE_CREATION_FAILED\]. - `notebookRuntimeType` 支援 = 與 !=。 notebookRuntimeType 列舉：\[USER_DEFINED, ONE_CLICK\]. - `machineType` 支援 = 與 !=。 - `acceleratorType` 支援 = 與 !=。 部分範例： - `notebookRuntime="notebookRuntime123"` - `displayName="myDisplayName"` 與 `displayName=~"myDisplayNameRegex"` - `notebookRuntimeTemplate="notebookRuntimeTemplate321"` - `healthState=HEALTHY` - `runtimeState=RUNNING` - `runtimeUser="test@google.com"` - `uiState=UI_RESOURCE_STATE_BEING_DELETED` - `notebookRuntimeType=USER_DEFINED` - `machineType=e2-standard-4` - `acceleratorType=NVIDIA_TESLA_T4` |
| `pageSize` | `integer` 選填。標準清單頁面大小。 |
| `pageToken` | `string` 選填。標準清單頁面 token。通常透過前一次 `NotebookService.ListNotebookRuntimes` 呼叫的 `ListNotebookRuntimesResponse.next_page_token` 取得。 |
| `readMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指定要讀取哪些欄位的遮罩。這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`. |
| `orderBy` | `string` 選填。以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後面加上 "desc" 可改為遞減排序。支援的欄位： - `display_name` - `create_time` - `update_time` 範例：`display_name, create_time desc`。 |

### FieldMask

| JSON representation |
|---|
| ``` { "paths": [ string ] } ``` |

| Fields ||
|---|---|
| `paths[]` | `string` 欄位遮罩路徑的集合。 |

## Output Schema

`NotebookService.ListNotebookRuntimes` 的回應訊息。

### ListNotebookRuntimesResponse

| JSON representation |
|---|
| ``` { "notebookRuntimes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime#Input.Schema.NotebookRuntime`) } ], "nextPageToken": string } ``` |

| Fields ||
|---|---|
| `notebookRuntimes[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime#Input.Schema.NotebookRuntime`)`` 所要求頁面中的 NotebookRuntime 清單。 |
| `nextPageToken` | `string` 用來擷取下一頁結果的 token。請傳遞至 `ListNotebookRuntimesRequest.page_token` 以取得該頁。 |

### NotebookRuntime

| JSON representation |
|---|
| ``` { "name": string, "runtimeUser": string, "notebookRuntimeTemplateRef": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime#Input.Schema.NotebookRuntimeTemplateRef`) }, "proxyUri": string, "createTime": string, "updateTime": string, "healthState": enum (`HealthState`), "displayName": string, "description": string, "serviceAccount": string, "runtimeState": enum (`RuntimeState`), "isUpgradable": boolean, "labels": { string: string, ... }, "expirationTime": string, "version": string, "notebookRuntimeType": enum (`NotebookRuntimeType`), "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`) }, "dataPersistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`) }, "idleShutdownConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookIdleShutdownConfig`) }, "eucConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookEucConfig`) }, "shieldedVmConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ShieldedVmConfig`) }, "networkTags": [ string ], "softwareConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookSoftwareConfig`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。NotebookRuntime 的資源名稱。 |
| `runtimeUser` | `string` 必填。NotebookRuntime 的使用者電子郵件。 |
| `notebookRuntimeTemplateRef` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime#Input.Schema.NotebookRuntimeTemplateRef`)`` 僅供輸出。指向此 NotebookRuntime 建立來源的 NotebookRuntimeTemplate。 |
| `proxyUri` | `string` 僅供輸出。用來存取 NotebookRuntime 的 Proxy 端點。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntime 的建立時間戳記。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntime 最近一次更新的時間戳記。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `healthState` | ``enum (`HealthState`)`` 僅供輸出。NotebookRuntime 的健康狀態。 |
| `displayName` | `string` 必填。NotebookRuntime 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `description` | `string` NotebookRuntime 的說明。 |
| `serviceAccount` | `string` 僅供輸出。已淘汰：此欄位已不再使用，改由「Agent Platform Notebook Service Account」（[service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com](mailto:service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com)）做為執行階段工作負載的身分。詳情請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account>。NotebookRuntime 工作負載執行時所用的服務帳戶。 |
| `runtimeState` | ``enum (`RuntimeState`)`` 僅供輸出。NotebookRuntime 的執行階段（執行個體）狀態。 |
| `isUpgradable` | `boolean` 僅供輸出。NotebookRuntime 是否可升級。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的 NotebookRuntime。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 NotebookRuntime 最多可關聯 64 個使用者標籤（系統標籤除外）。如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前置字元，且不可變更。NotebookRuntime 存在下列系統標籤： - "aiplatform.googleapis.com/notebook_runtime_gce_instance_id"：僅供輸出，其值為 Compute Engine 執行個體 ID。 - "aiplatform.googleapis.com/colab_enterprise_entry_service"：其值為 "bigquery" 或 "vertex"；若未提供，應為 "vertex"。用於描述進入服務，為 BigQuery 或 Vertex。含有 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `expirationTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntime 到期的時間戳記：1. 系統預先定義的 NotebookRuntime：建立後 24 小時。到期後，系統預先定義的執行階段將被刪除。2. 使用者建立的 NotebookRuntime：上次升級後 6 個月。到期後，使用者建立的執行階段將會停止並可進行升級。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `version` | `string` 僅供輸出。NotebookRuntime 的 VM 作業系統映像檔版本。 |
| `notebookRuntimeType` | ``enum (`NotebookRuntimeType`)`` 僅供輸出。筆記本執行階段的類型。 |
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`)`` 僅供輸出。筆記本執行階段所使用之單一機器的規格。 |
| `dataPersistentDiskSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`)`` 僅供輸出。附加至筆記本執行階段做為資料磁碟儲存空間的 \[persistent disk\]\[https://cloud.google.com/compute/docs/disks/persistent-disks\] 規格。 |
| `networkSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`)`` 僅供輸出。筆記本執行階段的網路規格。 |
| `idleShutdownConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookIdleShutdownConfig`)`` 僅供輸出。筆記本執行階段的閒置關機設定。 |
| `eucConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookEucConfig`)`` 僅供輸出。筆記本執行階段的 EUC 設定。 |
| `shieldedVmConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ShieldedVmConfig`)`` 僅供輸出。執行階段 Shielded VM 規格。 |
| `networkTags[]` | `string` 選填。要新增至執行階段的 Compute Engine 標記（請參閱 [為執行個體加上標記](https://cloud.google.com/vpc/docs/add-remove-network-tags)）。 |
| `softwareConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookSoftwareConfig`)`` 僅供輸出。筆記本執行階段的軟體設定。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` 僅供輸出。筆記本執行階段的客戶自控加密金鑰規格。 |
| `satisfiesPzs` | `boolean` 僅供輸出。保留供日後使用。 |
| `satisfiesPzi` | `boolean` 僅供輸出。保留供日後使用。 |

### NotebookRuntimeTemplateRef

| JSON representation |
|---|
| ``` { "notebookRuntimeTemplate": string } ``` |

| Fields ||
|---|---|
| `notebookRuntimeTemplate` | `string` 不可變更。NotebookRuntimeTemplate 的資源名稱。 |

### Timestamp

| JSON representation |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| Fields ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### LabelsEntry

| JSON representation |
|---|
| ``` { "key": string, "value": string } ``` |

| Fields ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### MachineSpec

| JSON representation |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`) } } ``` |

| Fields ||
|---|---|
| `machineType` | `string` 不可變更。機器類型。請參閱 [支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types)、[支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `DeployedModel`，此欄位為選填，預設值為 `n1-standard-2`。對於 `BatchPredictionJob` 或做為 `WorkerPoolSpec` 的一部分，此欄位為必填。 |
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可依 `accelerator_count` 附加至機器的加速器類型。 |
| `acceleratorCount` | `integer` 要附加至機器的加速器數量。對於加速器最佳化機器類型（<https://cloud.google.com/compute/docs/accelerator-optimized-machines>，可將 accelerator_count 設為 1 至 N，適用於具有 N 個 GPU 的機器。如果 accelerator_count 小於或等於 N / 2，Vertex 會將模型的複本共同排程至同一部 VM，以節省成本。舉例來說，如果機器類型為 a3-highgpu-8g，具有 8 個 H100 GPU，可將 accelerator_count 設為 1 至 8。如果 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型複本共同排程至同一部 VM，以節省成本。共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給該 VM 上的複本。舉例來說，可以預期在 8 GPU VM 中要求 2 個 GPU 的共同排程複本，將獲得該 VM 的 25% CPU、記憶體與儲存空間。請注意，此功能與 \[multihost_gpu_node_count\]\[\] 不相容。設定 multihost_gpu_node_count 時，將不會啟用共同排程。 |
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定時，要求的加速器會分割成較小的 GPU 分割區。舉例來說，如果要求 8 個 NVIDIA A100 GPU 單元，且 gpu_partition_size="1g.10gb"，服務會建立 8 \* 7 = 56 個已分割的 MIG 執行個體。分割區大小必須是要求的加速器支援的值。如需可用的分割區大小，請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions)。如果已設定，accelerator_count 應設為 1。 |
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 提供的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。 |
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何使用預留資源的設定。 |

### ReservationAffinity

| JSON representation |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| Fields ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預留親和性類型。 |
| `key` | `string` 選填。對應於預留資源的標籤鍵。若要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 做為鍵，並指定您的預留名稱做為其值。 |
| `values[]` | `string` 選填。對應於預留資源的標籤值。必須是預留或預留區塊的完整資源名稱。 |

### PersistentDiskSpec

| JSON representation |
|---|
| ``` { "diskType": string, "diskSizeGb": string } ``` |

| Fields ||
|---|---|
| `diskType` | `string` 磁碟類型（預設為 "pd-standard"）。有效值："pd-ssd"（Persistent Disk 固態硬碟）、"pd-standard"（Persistent Disk 傳統硬碟）、"pd-balanced"（平衡式 Persistent Disk）、"pd-extreme"（極致 Persistent Disk） |
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 磁碟大小（以 GB 計，預設為 100GB）。 |

### NetworkSpec

| JSON representation |
|---|
| ``` { "enableInternetAccess": boolean, "network": string, "subnetwork": string } ``` |

| Fields ||
|---|---|
| `enableInternetAccess` | `boolean` 是否啟用公開網際網路存取。預設為 false。 |
| `network` | `string` Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) 的完整名稱 |
| `subnetwork` | `string` 此執行個體所在子網路的名稱。格式：`projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

### NotebookIdleShutdownConfig

| JSON representation |
|---|
| ``` { "idleTimeout": string, "idleShutdownDisabled": boolean } ``` |

| Fields ||
|---|---|
| `idleTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 必填。持續時間精確到秒。在 Notebook 中，閒置逾時精確到分鐘，因此 idle_timeout（秒）的範圍為：10 \* 60 \~ 1440 \* 60。以秒表示的持續時間，最多可有九位小數位數，並以 '`s`' 結尾。範例：`"3.5s"`。 |
| `idleShutdownDisabled` | `boolean` 是否已在此 NotebookRuntimeTemplate 中停用閒置關機。 |

### Duration

| JSON representation |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| Fields ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### NotebookEucConfig

| JSON representation |
|---|
| ``` { "eucDisabled": boolean, "bypassActasCheck": boolean } ``` |

| Fields ||
|---|---|
| `eucDisabled` | `boolean` 僅供輸入。是否已在此 NotebookRuntimeTemplate 中停用 EUC。在 proto3 中，布林值的預設值為 false。因此，依預設，NotebookRuntimeTemplate 會啟用 EUC。 |
| `bypassActasCheck` | `boolean` 僅供輸出。是否略過附加至 VM 的服務帳戶的 ActAs 檢查。若為 false，我們需要對預設 Compute Engine 服務帳戶進行 ActAs 檢查。建立 Runtime 時，系統會使用預設 Compute Engine 服務帳戶配置 VM。任何要求使用此 Runtime 的使用者，都需要具備對此 SA 的服務帳戶使用者（ActAs）權限。若為 true，Runtime 擁有者正在使用 EUC，不需要上述權限，因為 VM 不再使用預設 Compute Engine SA，而是使用 P4SA。 |

### ShieldedVmConfig

| JSON representation |
|---|
| ``` { "enableSecureBoot": boolean } ``` |

| Fields ||
|---|---|
| `enableSecureBoot` | `boolean` 定義執行個體是否已啟用 [Secure Boot](https://cloud.google.com/compute/shielded-vm/docs/shielded-vm#secure-boot)。Secure Boot 會驗證所有開機元件的數位簽章，並在簽章驗證失敗時停止開機程序，有助於確保系統僅執行正版軟體。 |

### NotebookSoftwareConfig

| JSON representation |
|---|
| ``` { "env": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EnvVar`) } ], "postStartupScriptConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PostStartupScriptConfig`) }, // Union field `runtime_image` can be only one of the following: "colabImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ColabImage`) } // End of list of possible types for union field `runtime_image`. } ``` |

| Fields ||
|---|---|
| `env[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EnvVar`)`` 選填。要傳遞至容器的環境變數。上限為 100 個。 |
| `postStartupScriptConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PostStartupScriptConfig`)`` 選填。啟動後指令碼設定。 |
| Union field `runtime_image`。`runtime_image` 只能是下列其中一項： ||
| `colabImage` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ColabImage`)`` 選填。Google 代管的 NotebookRuntime colab 映像檔。 |

### ColabImage

| JSON representation |
|---|
| ``` { "releaseName": string, "description": string } ``` |

| Fields ||
|---|---|
| `releaseName` | `string` 選填。NotebookRuntime Colab 映像檔的版本名稱，例如 "py310"。如果未指定，預設為最新版本。 |
| `description` | `string` 僅供輸出。由系統填入的指定 colab 映像檔版本的易讀說明。範例："Python 3.10"、"Latest - current Python 3.11" |

### EnvVar

| JSON representation |
|---|
| ``` { "name": string, "value": string } ``` |

| Fields ||
|---|---|
| `name` | `string` 必填。環境變數的名稱。必須是有效的 C 識別碼。 |
| `value` | `string` 必填。參照 $(VAR_NAME) 的變數會使用容器中先前定義的環境變數，以及任何服務環境變數進行展開。如果無法解析變數，輸入字串中的參照將維持不變。$(VAR_NAME) 語法可以使用雙 $$ 逸出，例如：$$(VAR_NAME)。逸出的參照一律不會展開，無論變數是否存在。 |

### PostStartupScriptConfig

| JSON representation |
|---|
| ``` { "postStartupScript": string, "postStartupScriptUrl": string, "postStartupScriptBehavior": enum (`PostStartupScriptBehavior`) } ``` |

| Fields ||
|---|---|
| `postStartupScript` | `string` 選填。執行階段啟動後要執行的啟動後指令碼。 |
| `postStartupScriptUrl` | `string` 選填。要下載的啟動後指令碼網址。範例：`gs://bucket/script.sh` |
| `postStartupScriptBehavior` | ``enum (`PostStartupScriptBehavior`)`` 選填。定義下載與執行行為的啟動後指令碼行為。 |

### EncryptionSpec

| JSON representation |
|---|
| ``` { "kmsKeyName": string } ``` |

| Fields ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### Tool Annotations

Destructive Hint: ❌ \| Idempotent Hint: ✅ \| Read Only Hint: ✅ \| Open World Hint: ❌