---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `notebook_execution_create_job`

建立並啟動 Colab Enterprise 筆記本執行工作。使用此工具在 Agent Platform 上執行筆記本。格式：'projects/{project_id}/locations/{region}'。重要：{region} 請使用目前上下文中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `notebook_execution_create_job` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "notebook_execution_create_job", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

\[NotebookService.CreateNotebookExecutionJob\] 的請求訊息。

### CreateNotebookExecutionJobRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "notebookExecutionJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`) }, "notebookExecutionJobId": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要在其中建立 NotebookExecutionJob 的位置資源名稱。格式： `projects/{project}/locations/{location}` |
| `notebookExecutionJob` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`)`` 必填。要建立的 NotebookExecutionJob。|
| `notebookExecutionJobId` | `string` 選填。使用者指定的 NotebookExecutionJob ID。|

### NotebookExecutionJob

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "executionTimeout": string, "scheduleResourceName": string, "jobState": enum (`JobState`), "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "kernelName": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, // Union field `notebook_source` can be only one of the following: "dataformRepositorySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`) }, "gcsNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`) }, "directNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`) } // End of list of possible types for union field `notebook_source`. // Union field `environment_spec` can be only one of the following: "notebookRuntimeTemplateResourceName": string, "customEnvironmentSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`) } // End of list of possible types for union field `environment_spec`. // Union field `execution_sink` can be only one of the following: "gcsOutputUri": string // End of list of possible types for union field `execution_sink`. // Union field `execution_identity` can be only one of the following: "executionUser": string, "serviceAccount": string // End of list of possible types for union field `execution_identity`. // Union field `runtime_environment` can be only one of the following: "workbenchRuntime": { object (`WorkbenchRuntime`) } // End of list of possible types for union field `runtime_environment`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。此 NotebookExecutionJob 的資源名稱。格式： `projects/{project_id}/locations/{location}/notebookExecutionJobs/{job_id}` |
| `displayName` | `string` NotebookExecutionJob 的顯示名稱。名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。|
| `executionTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 執行工作以秒為單位的最長執行時間（預設為 86400s / 24 hrs）。以不超過九位小數的秒數表示的持續時間，結尾為「`s`」。範例： `"3.5s"`。|
| `scheduleResourceName` | `string` 如果此工作由排程觸發，該排程的資源名稱。格式： `projects/{project_id}/locations/{location}/schedules/{schedule_id}` |
| `jobState` | ``enum (`JobState`)`` 僅供輸出。NotebookExecutionJob 的狀態。|
| `status` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。NotebookExecutionJob 完成時會填入此欄位。筆記本執行期間發生錯誤時，會填入錯誤詳細資訊。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 建立的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `labels` | `map (key: string, value: string)` 使用者定義中繼資料的標籤，用於整理 NotebookExecutionJobs。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。請參閱 <https://goo.gl/xmQnxf> ，以取得更多標籤資訊與範例。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前置詞，且不可變更。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `kernelName` | `string` 筆記本執行期間要使用的核心名稱。如果未設定，則使用預設核心。|
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` 筆記本執行工作的客戶代管加密金鑰規格。如果 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookRuntimeTemplate` 具有加密規格，此欄位會自動填入。|
| Union field `notebook_source`。輸入筆記本。 `notebook_source` 只能是下列其中之一：||
| `dataformRepositorySource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`)`` 指向單一檔案筆記本存放區的 Dataform Repository。|
| `gcsNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`)`` 指向 ipynb 檔案的 Cloud Storage url。格式： `gs://bucket/notebook_file.ipynb` |
| `directNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`)`` 輸入筆記本檔案的內容。|
| Union field `environment_spec`。執行工作要使用的運算設定。 `environment_spec` 只能是下列其中之一：||
| `notebookRuntimeTemplateResourceName` | `string` 要用來取得運算設定的 NotebookRuntimeTemplate。|
| `customEnvironmentSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`)`` 執行工作的自訂運算設定。|
| Union field `execution_sink`。儲存筆記本執行結果的位置。 `execution_sink` 只能是下列其中之一：||
| `gcsOutputUri` | `string` 要將結果上傳到的 Cloud Storage 位置。格式： `gs://bucket-name` |
| Union field `execution_identity`。要以其身分執行工作的身分。 `execution_identity` 只能是下列其中之一：||
| `executionUser` | `string` 要以其身分執行工作的使用者電子郵件。僅 Colab 執行階段支援。|
| `serviceAccount` | `string` 要以其身分執行工作的服務帳戶。|
| Union field `runtime_environment`。筆記本執行工作的執行階段環境。如果未指定，則使用 Colab 的預設執行階段。 `runtime_environment` 只能是下列其中之一：||
| `workbenchRuntime` | ``object (`WorkbenchRuntime`)`` 筆記本執行要使用的 Workbench 執行階段設定。|

### DataformRepositorySource

| JSON 表示法 |
|---|
| ``` { "dataformRepositoryResourceName": string, "commitSha": string } ``` |

| 欄位 ||
|---|---|
| `dataformRepositoryResourceName` | `string` Dataform Repository 的資源名稱。格式： `projects/{project_id}/locations/{location}/repositories/{repository_id}` |
| `commitSha` | `string` 讀取存放區時要使用的認可 SHA。如果未設定，檔案將以 HEAD 讀取。|

### GcsNotebookSource

| JSON 表示法 |
|---|
| ``` { "uri": string, "generation": string } ``` |

| 欄位 ||
|---|---|
| `uri` | `string` 指向 ipynb 檔案的 Cloud Storage uri。格式： `gs://bucket/notebook_file.ipynb` |
| `generation` | `string` 要讀取的 Cloud Storage 物件版本。如果未設定，則讀取物件的目前版本。請參閱 <https://cloud.google.com/storage/docs/metadata#generation-number>。|

### DirectNotebookSource

| JSON 表示法 |
|---|
| ``` { "content": string } ``` |

| 欄位 ||
|---|---|
| `content` | `string (https://developers.google.com/discovery/v1/type-format format)` 輸入筆記本檔案經 base64 編碼的內容。base64 編碼的字串。|

### CustomEnvironmentSpec

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`) }, "persistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`) } } ``` |

| 欄位 ||
|---|---|
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`)`` 執行工作的單一機器規格。|
| `persistentDiskSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`)`` 執行工作要附加的持續性磁碟規格。|
| `networkSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`)`` 執行工作要使用的網路設定。|

### MachineSpec

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`) } } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 不可變更。機器的類型。請參閱 [支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types) 請參閱 [支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `DeployedModel` 此欄位為選填，預設值為 `n1-standard-2`。對於 `BatchPredictionJob` ，或作為 `WorkerPoolSpec` 的一部分，此欄位為必填。|
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可附加到機器的加速器類型，依據 `accelerator_count`。|
| `acceleratorCount` | `integer` 要附加到機器的加速器數量。對於加速器最佳化機器類型（<https://cloud.google.com/compute/docs/accelerator-optimized-machines>，機器有 N 個 GPU 時，可將 accelerator_count 設為 1 到 N。如果 accelerator_count 小於或等於 N / 2，Vertex 會將模型的副本共同排程到同一部 VM，以節省成本。例如，如果機器類型為 a3-highgpu-8g（有 8 個 H100 GPU），可將 accelerator_count 設為 1 到 8。如果 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型副本共同排程到同一部 VM，以節省成本。共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給該 VM 上的副本。例如，可預期在 8 GPU VM 上要求 2 個 GPU 的共同排程副本，會收到該 VM 25% 的 CPU、記憶體與儲存空間。請注意，此功能與 \[multihost_gpu_node_count\]\[\] 不相容。設定 multihost_gpu_node_count 後，將不會啟用共同排程。|
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定後，請求的加速器會分割成較小的 GPU 分割區。例如，如果請求 8 個 NVIDIA A100 GPU，且 gpu_partition_size="1g.10gb"，服務會建立 8 \* 7 = 56 個已分割的 MIG 執行個體。分割區大小必須是請求的加速器支援的值。請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions) ，以查看可用的分割區大小。如果已設定，accelerator_count 應設為 1。|
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 提供的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。|
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何使用預訂的設定。|

### ReservationAffinity

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| 欄位 ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預訂親和性類型。|
| `key` | `string` 選填。對應於預訂資源的標籤鍵。如要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 作為鍵，並指定預訂的名稱作為其值。|
| `values[]` | `string` 選填。對應於預訂資源的標籤值。必須是預訂或預訂區塊的完整資源名稱。|

### PersistentDiskSpec

| JSON 表示法 |
|---|
| ``` { "diskType": string, "diskSizeGb": string } ``` |

| 欄位 ||
|---|---|
| `diskType` | `string` 磁碟類型（預設為 "pd-standard"）。有效值："pd-ssd"（Persistent Disk 固態硬碟）"pd-standard"（Persistent Disk 傳統硬碟）"pd-balanced"（平衡型 Persistent Disk）"pd-extreme"（極限型 Persistent Disk）|
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 磁碟大小（以 GB 為單位，預設為 100GB）。|

### NetworkSpec

| JSON 表示法 |
|---|
| ``` { "enableInternetAccess": boolean, "network": string, "subnetwork": string } ``` |

| 欄位 ||
|---|---|
| `enableInternetAccess` | `boolean` 是否啟用公開網際網路存取。預設為 false。|
| `network` | `string` Compute Engine 的完整名稱 [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) |
| `subnetwork` | `string` 此執行個體所在的子網路名稱。格式： `projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 與 +315,576,000,000 之間（含）。注意：這些邊界值的計算方式為：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 以奈秒解析度表示的時間跨度的帶正負號秒小數。不到一秒的持續時間以 0 `seconds` 欄位，以及正值或負值的 `nanos` 欄位。對於持續時間達一秒以上的情況， `nanos` 欄位的值必須與 `seconds` 欄位的正負號相同。必須介於 -999,999,999 與 +999,999,999 之間（含）。|

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code`的列舉值。|
| `message` | `string` 供開發人員閱讀的錯誤訊息，應以英文撰寫。任何供使用者閱讀的錯誤訊息都應本地化，並以 `google.rpc.Status.details` 欄位傳送，或由用戶端本地化。|
| `details[]` | `object` 承載錯誤詳細資訊的訊息清單。API 可使用一組通用的訊息類型。包含任意類型欄位的物件。額外的欄位 `"@type"` 包含用於識別類型的 URI。範例： `{ "id": 1234, "@type": "types.example.com/standard/id" }`。|

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 使用由結尾為斜線的前置詞與完整類型名稱組成的 URI 參照，識別已序列化的 Protobuf 訊息類型。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 必須是標準形式、不含前導圓點的完整類型名稱。請勿在這些 URI 參照上寫入配置，以免用戶端嘗試聯繫它們。前置詞可任意指定，Protobuf 實作預期會直接去除最後一個 `/` 之前的所有內容，以識別類型。 `type.googleapis.com/` 是某些舊版實作要求的常見預設前置詞。此前置詞並不表示類型的來源，且包含它的 URI 預期不會回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言）：參照內容只能由英數字元、百分比編碼跳脫字元，以及下列集合中的字元組成（不含外層反引號）： `/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其反跳脫，以免與現有剖析器混淆。例如， `type.googleapis.com%2FFoo` 應予以拒絕。在原始設計中， `Any`，當時曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作，且認為聯繫這些網址有問題並有潛在安全疑慮。請勿嘗試聯繫類型網址。|
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述的類型的 Protobuf 序列化內容。base64 編碼的字串。|

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含）（相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。|
| `nanos` | `integer` 以奈秒解析度表示的非負秒小數。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值仍必須具有向前計時的非負 nanos 值。必須介於 0 與 999,999,999 之間（含）。|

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

## 輸出結構描述

此資源代表長時間執行的作業，即網路 API 呼叫的結果。

### Operation

| JSON 表示法 |
|---|
| ``` { "name": string, "metadata": { "@type": string, field1: ..., ... }, "done": boolean, // Union field `result` can be only one of the following: "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "response": { "@type": string, field1: ..., ... } // End of list of possible types for union field `result`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 伺服器指派的名稱，僅在最初傳回它的同一服務內具有唯一性。如果使用預設 HTTP 對應， `name` 應為以 `operations/{unique_id}`結尾的資源名稱。|
| `metadata` | `object` 與作業相關的服務專屬中繼資料。通常包含進度資訊與常見中繼資料，例如建立時間。某些服務可能不會提供這類中繼資料。任何傳回長時間執行作業的方法都應記錄中繼資料類型（如果有）。包含任意類型欄位的物件。額外的欄位 `"@type"` 包含用於識別類型的 URI。範例： `{ "id": 1234, "@type": "types.example.com/standard/id" }`。|
| `done` | `boolean` 如果值為 `false`，表示作業仍在進行中。如果 `true`，作業已完成，且 `error` 或 `response` 可供使用。|
| Union field `result`。作業結果，可能是 `error` 或有效的 `response`。如果 `done` == `false`，則 `error` 與 `response` 皆未設定。如果 `done` == `true`， `error` 或 `response` 其中正好一個可以設定。某些服務可能不會提供結果。 `result` 只能是下列其中之一：||
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 作業失敗或取消時的錯誤結果。|
| `response` | `object` 作業正常、成功的回應。如果原始方法在成功時不傳回任何資料，例如 `Delete`，回應為 `google.protobuf.Empty`。如果原始方法是標準的 `Get`／`Create`／`Update`，回應應為資源。對於其他方法，回應應具有類型 `XxxResponse`，其中 `Xxx` 為原始方法名稱。例如，如果原始方法名稱為 `TakeSnapshot()`，推斷的回應類型為 `TakeSnapshotResponse`。包含任意類型欄位的物件。額外的欄位 `"@type"` 包含用於識別類型的 URI。範例： `{ "id": 1234, "@type": "types.example.com/standard/id" }`。|

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 使用由結尾為斜線的前置詞與完整類型名稱組成的 URI 參照，識別已序列化的 Protobuf 訊息類型。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 必須是標準形式、不含前導圓點的完整類型名稱。請勿在這些 URI 參照上寫入配置，以免用戶端嘗試聯繫它們。前置詞可任意指定，Protobuf 實作預期會直接去除最後一個 `/` 之前的所有內容，以識別類型。 `type.googleapis.com/` 是某些舊版實作要求的常見預設前置詞。此前置詞並不表示類型的來源，且包含它的 URI 預期不會回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言）：參照內容只能由英數字元、百分比編碼跳脫字元，以及下列集合中的字元組成（不含外層反引號）： `/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其反跳脫，以免與現有剖析器混淆。例如， `type.googleapis.com%2FFoo` 應予以拒絕。在原始設計中， `Any`，當時曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作，且認為聯繫這些網址有問題並有潛在安全疑慮。請勿嘗試聯繫類型網址。|
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述的類型的 Protobuf 序列化內容。base64 編碼的字串。|

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code`的列舉值。|
| `message` | `string` 供開發人員閱讀的錯誤訊息，應以英文撰寫。任何供使用者閱讀的錯誤訊息都應本地化，並以 `google.rpc.Status.details` 欄位傳送，或由用戶端本地化。|
| `details[]` | `object` 承載錯誤詳細資訊的訊息清單。API 可使用一組通用的訊息類型。包含任意類型欄位的物件。額外的欄位 `"@type"` 包含用於識別類型的 URI。範例： `{ "id": 1234, "@type": "types.example.com/standard/id" }`。|

### Tool Annotations

破壞性提示：❌ | 冪等性提示：❌ | 唯讀提示：❌ | 開放世界提示：❌