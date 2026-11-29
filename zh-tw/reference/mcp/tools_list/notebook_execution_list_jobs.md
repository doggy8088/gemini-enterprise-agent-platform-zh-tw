---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_list_jobs"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `notebook_execution_list_jobs`

列出您的 Colab Enterprise 筆記本執行作業。使用此工具查看過去與目前筆記本執行的狀態。格式：'projects/{project_id}/locations/{region}'。重要事項：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供一個區域。請勿使用 'global'。重要事項：如果傳回的清單為空，表示此位置目前沒有任何執行作業；這並非系統故障。在此情況下，您應告知使用者，並詢問他們是否要使用 notebook_execution_create_job 工具建立新的執行作業。

下列範例示範如何使用 `curl` 呼叫 `notebook_execution_list_jobs` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "notebook_execution_list_jobs", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`NotebookService.ListNotebookExecutionJobs` 的請求訊息。

### ListNotebookExecutionJobsRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "filter": string, "pageSize": integer, "pageToken": string, "orderBy": string, "view": enum (`NotebookExecutionJobView`) } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要從中列出 NotebookExecutionJobs 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`|
| `filter` | `string` 選填。篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。- `notebookExecutionJob` 支援 = 與 !=。`notebookExecutionJob` 代表 NotebookExecutionJob ID。- `displayName` 支援 =、!= 與 regex。- `schedule` 支援 =、!= 與 regex。部分範例：\* `notebookExecutionJob="123"` \* `notebookExecutionJob="my-execution-job"` \* `displayName="myDisplayName"` 與 `displayName=~"myDisplayNameRegex"` |
| `pageSize` | `integer` 選填。標準清單頁面大小。|
| `pageToken` | `string` 選填。標準清單頁面 token。通常透過前一次 `NotebookService.ListNotebookExecutionJobs` 呼叫的 `ListNotebookExecutionJobsResponse.next_page_token` 取得。|
| `orderBy` | `string` 選填。要排序的欄位清單，以逗號分隔，按遞增順序排序。在欄位名稱後使用 "desc" 表示遞減排序。支援的欄位：- `display_name` - `create_time` - `update_time` 範例：`display_name, create_time desc`。 |
| `view` | ``enum (`NotebookExecutionJobView`)`` 選填。NotebookExecutionJob 檢視。預設為 BASIC。|

## 輸出結構描述

`NotebookService.CreateNotebookExecutionJob` 的回應訊息。

### ListNotebookExecutionJobsResponse

| JSON 表示法 |
|---|
| ``` { "notebookExecutionJobs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `notebookExecutionJobs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`)`` 所請求頁面中的 NotebookExecutionJobs 清單。|
| `nextPageToken` | `string` 用於擷取下一頁結果的 token。請將其傳遞至 `ListNotebookExecutionJobsRequest.page_token` 以取得該頁面。|

### NotebookExecutionJob

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "executionTimeout": string, "scheduleResourceName": string, "jobState": enum (`JobState`), "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "kernelName": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, // Union field `notebook_source` can be only one of the following: "dataformRepositorySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`) }, "gcsNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`) }, "directNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`) } // End of list of possible types for union field `notebook_source`. // Union field `environment_spec` can be only one of the following: "notebookRuntimeTemplateResourceName": string, "customEnvironmentSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`) } // End of list of possible types for union field `environment_spec`. // Union field `execution_sink` can be only one of the following: "gcsOutputUri": string // End of list of possible types for union field `execution_sink`. // Union field `execution_identity` can be only one of the following: "executionUser": string, "serviceAccount": string // End of list of possible types for union field `execution_identity`. // Union field `runtime_environment` can be only one of the following: "workbenchRuntime": { object (`WorkbenchRuntime`) } // End of list of possible types for union field `runtime_environment`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。此 NotebookExecutionJob 的資源名稱。格式：`projects/{project_id}/locations/{location}/notebookExecutionJobs/{job_id}`|
| `displayName` | `string` NotebookExecutionJob 的顯示名稱。名稱最多可為 128 個字元，可由任何 UTF-8 字元組成。|
| `executionTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 執行作業的最長執行時間，以秒為單位（預設為 86400 秒／24 小時）。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。 |
| `scheduleResourceName` | `string` 如果此作業是由排程觸發，該排程的 Schedule 資源名稱。格式：`projects/{project_id}/locations/{location}/schedules/{schedule_id}`|
| `jobState` | ``enum (`JobState`)`` 僅供輸出。NotebookExecutionJob 的狀態。|
| `status` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。在 NotebookExecutionJob 完成時填入。筆記本執行期間發生錯誤時，會填入錯誤詳細資料。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 上次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理 NotebookExecutionJobs。標籤索引鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線和連字號。允許使用國際字元。如要進一步瞭解標籤與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤索引鍵以 "aiplatform.googleapis.com/" 為前置字元，且不可變更。 包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `kernelName` | `string` 筆記本執行期間要使用的核心名稱。如果未設定，則使用預設核心。|
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` 筆記本執行作業的客戶管理加密金鑰規格。如果 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookRuntimeTemplate` 具有加密規格，系統會自動填入此欄位。 |
| Union field `notebook_source`。輸入筆記本。`notebook_source` 只能是下列其中之一：||
| `dataformRepositorySource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`)`` 指向單一檔案筆記本存放區的 Dataform Repository。|
| `gcsNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`)`` 指向 ipynb 檔案的 Cloud Storage 網址。格式：`gs://bucket/notebook_file.ipynb`|
| `directNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`)`` 輸入筆記本檔案的內容。|
| Union field `environment_spec`。執行作業要使用的運算設定。`environment_spec` 只能是下列其中之一：||
| `notebookRuntimeTemplateResourceName` | `string` 要從中取得運算設定的 NotebookRuntimeTemplate。|
| `customEnvironmentSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`)`` 執行作業的自訂運算設定。|
| Union field `execution_sink`。儲存筆記本執行結果的位置。`execution_sink` 只能是下列其中之一：||
| `gcsOutputUri` | `string` 要上傳結果的 Cloud Storage 位置。格式：`gs://bucket-name`|
| Union field `execution_identity`。執行時要使用的身分。`execution_identity` 只能是下列其中之一：||
| `executionUser` | `string` 執行時要使用的使用者電子郵件地址。僅 Colab 執行階段支援。|
| `serviceAccount` | `string` 執行時要使用的服務帳戶。|
| Union field `runtime_environment`。筆記本執行作業的執行階段環境。如果未指定，則使用 Colab 的預設執行階段。`runtime_environment` 只能是下列其中之一：||
| `workbenchRuntime` | ``object (`WorkbenchRuntime`)`` 筆記本執行要使用的 Workbench 執行階段設定。|

### DataformRepositorySource

| JSON 表示法 |
|---|
| ``` { "dataformRepositoryResourceName": string, "commitSha": string } ``` |

| 欄位 ||
|---|---|
| `dataformRepositoryResourceName` | `string` Dataform Repository 的資源名稱。格式：`projects/{project_id}/locations/{location}/repositories/{repository_id}`|
| `commitSha` | `string` 讀取存放區時要使用的認可 SHA。如果未設定，檔案會在 HEAD 讀取。|

### GcsNotebookSource

| JSON 表示法 |
|---|
| ``` { "uri": string, "generation": string } ``` |

| 欄位 ||
|---|---|
| `uri` | `string` 指向 ipynb 檔案的 Cloud Storage URI。格式：`gs://bucket/notebook_file.ipynb`|
| `generation` | `string` 要讀取的 Cloud Storage 物件版本。如果未設定，則讀取物件的目前版本。請參閱 <https://cloud.google.com/storage/docs/metadata#generation-number>。|

### DirectNotebookSource

| JSON 表示法 |
|---|
| ``` { "content": string } ``` |

| 欄位 ||
|---|---|
| `content` | `string (https://developers.google.com/discovery/v1/type-format format)` 輸入筆記本檔案經 base64 編碼的內容。Base64 編碼的字串。|

### CustomEnvironmentSpec

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`) }, "persistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`) } } ``` |

| 欄位 ||
|---|---|
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`)`` 執行作業的單一機器規格。|
| `persistentDiskSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`)`` 要為執行作業附加的永久磁碟規格。|
| `networkSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`)`` 執行作業要使用的網路設定。|

### MachineSpec

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`) } } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 不可變更。機器的類型。請參閱[支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types) 請參閱[支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `DeployedModel`，此欄位為選填，預設值為 `n1-standard-2`。對於 `BatchPredictionJob` 或作為 `WorkerPoolSpec` 的一部分，此欄位為必填。 |
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可依 `accelerator_count` 附加至機器的加速器類型。 |
| `acceleratorCount` | `integer` 要附加至機器的加速器數量。對於加速器最佳化機器類型 (<https://cloud.google.com/compute/docs/accelerator-optimized-machines>，使用者可以將 accelerator_count 設為 1 至 N（機器具有 N 個 GPU）。如果 accelerator_count 小於或等於 N / 2，Vertex 會將模型的副本共同排程到同一部 VM，以節省成本。例如，如果機器類型為 a3-highgpu-8g，具有 8 個 H100 GPU，使用者可以將 accelerator_count 設為 1 至 8。如果 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型副本共同排程到同一部 VM，以節省成本。共同排程時，VM 上的 CPU、記憶體和儲存空間會分配給該 VM 上的副本。例如，假設一個共同排程的副本在 8 GPU 的 VM 中要求 2 個 GPU，預計可獲得該 VM 的 CPU、記憶體和儲存空間的 25%。請注意，此功能與 \[multihost_gpu_node_count\]\[\] 不相容。設定 multihost_gpu_node_count 後，不會啟用共同排程。 |
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定時，要求的加速器會分割成較小的 GPU 分割區。舉例來說，如果要求 8 個 NVIDIA A100 GPU 單元，且 gpu_partition_size="1g.10gb"，服務會建立 8 \* 7 = 56 個已分割的 MIG 執行個體。分割區大小必須是要求的加速器支援的值。如需可用的分割區大小，請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions)。如果已設定，accelerator_count 應設為 1。 |
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 提供的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。 |
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何取用預留資源的設定。 |

### ReservationAffinity

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| 欄位 ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預留親和性類型。|
| `key` | `string` 選填。對應於預留資源的標籤鍵。若要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 做為鍵，並指定您的預留名稱做為其值。|
| `values[]` | `string` 選填。對應於預留資源的標籤值。必須是預留或預留區塊的完整資源名稱。|

### PersistentDiskSpec

| JSON 表示法 |
|---|
| ``` { "diskType": string, "diskSizeGb": string } ``` |

| 欄位 ||
|---|---|
| `diskType` | `string` 磁碟的類型（預設為 "pd-standard"）。有效值："pd-ssd"（Persistent Disk Solid State Drive）"pd-standard"（Persistent Disk Hard Disk Drive）"pd-balanced"（Balanced Persistent Disk）"pd-extreme"（Extreme Persistent Disk）|
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 磁碟大小，以 GB 為單位（預設為 100GB）。|

### NetworkSpec

| JSON 表示法 |
|---|
| ``` { "enableInternetAccess": boolean, "network": string, "subnetwork": string } ``` |

| 欄位 ||
|---|---|
| `enableInternetAccess` | `boolean` 是否啟用公開網際網路存取。預設為 false。|
| `network` | `string` Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) 的完整名稱|
| `subnetwork` | `string` 此執行個體所在子網路的名稱。格式：`projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}`|

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string` 面向開發人員的錯誤訊息，應以英文撰寫。任何面向使用者的錯誤訊息都應在地化，並透過 `google.rpc.Status.details` 欄位傳送，或由用戶端進行在地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。 包含任意類型欄位的物件。額外的 `"@type"` 欄位包含可識別該類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 可識別序列化 Protobuf 訊息的類型，使用由結尾為斜線的前置字元與完整限定類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型以標準形式表示的完整限定名稱，且不含前置句點。請勿在這些 URI 參照上寫入配置，以免用戶端嘗試連線至這些參照。前置字元是任意的，Protobuf 實作預期只會去除最後一個 `/` 之前的所有內容（包含該斜線）來識別類型。`type.googleapis.com/` 是常見的預設前置字元，部分舊版實作會要求使用此值。此前置字元並不表示該類型的來源，包含它的 URI 也不預期會回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並額外受限（就文字格式而言）為參照內容僅能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原為逸出字元，以免與現有的剖析器混淆。例如，應拒絕 `type.googleapis.com%2FFoo`。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作這項功能，並認為連線至這些網址有問題且可能造成安全性問題。請勿嘗試連線至類型網址。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 存放由 type_url 所描述之類型的 Protobuf 序列化內容。Base64 編碼的字串。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用於保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。|

### Tool Annotations

Destructive Hint: ❌ \| Idempotent Hint: ✅ \| Read Only Hint: ✅ \| Open World Hint: ❌