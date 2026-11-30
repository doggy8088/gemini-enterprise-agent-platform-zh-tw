---
title: "CustomJobSpec"
original_title: "CustomJobSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec"
lastmod: "2026-09-02T20:34:10+00:00"
---

代表 CustomJob 的規格。
欄位 `persistentResourceId` `string` 選填。相同專案與位置內用來執行此作業的 PersistentResource 識別碼

如果指定此欄位，作業會在 PersistentResource 持有的現有機器上執行，而非隨需短暫機器。作業上的網路與 CMEK 設定應與 PersistentResource 上的設定一致，否則作業會遭到拒絕。
`workerPoolSpecs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#WorkerPoolSpec`)`` 必填。工作站集區的規格，包含機器類型與 Docker 映像檔。除第一個工作站集區外，其餘皆為選填，可提供空值略過。
`scheduling` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#Scheduling`)`` CustomJob 的排程選項。
`serviceAccount` `string` 指定工作負載執行身分帳戶的服務帳戶。提交作業的使用者必須對此執行身分帳戶具備代理（act-as）權限。如果未指定，則使用 CustomJob 專案的 [Agent Platform Custom code service Agent](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents)。
`network` `string` 選填。作業應對接的 Compute Engine [network](https://docs.cloud.google.com/compute/docs/networks-and-firewalls#networks) 完整名稱。例如 `projects/12345/global/networks/myVPC`。[Format](https://docs.cloud.google.com/compute/docs/reference/rest/v1/networks/insert) 的格式為 `projects/{project}/global/networks/{network}`。其中 {project} 是專案編號，例如 `12345`，{network} 是網路名稱。

若要指定此欄位，您必須已[為 Agent Platform 設定 VPC 網路對接](https://cloud.google.com/vertex-ai/docs/general/vpc-peering)。

如果未指定此欄位，作業不會與任何網路對接。
`reservedIpRanges[]` `string` 選填。此作業可使用的 VPC 網路下已保留 IP 範圍名稱清單。

如果設定此欄位，我們會將作業部署在提供的 IP 範圍內。否則，作業會部署到所提供 VPC 網路下的任何 IP 範圍。

範例：\['vertex-ai-ip-range'\]。
`pscInterfaceConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PscInterfaceConfig`)`` 選填。CustomJob 的 PSC-I 設定。
`baseOutputDirectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`)`` 儲存此 CustomJob 或 HyperparameterTuningJob 輸出的 Cloud Storage 位置。就 HyperparameterTuningJob 而言，支援 Trial 的每個子 CustomJob 的 baseOutputDirectory 會設為其父 HyperparameterTuningJob 的 baseOutputDirectory 下一個子目錄，名稱為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies.trials#Trial.FIELDS.id`。

設定此欄位時，下列 Agent Platform 環境變數會傳遞給容器或 Python 模組：

就 CustomJob 而言：

- AIP_MODEL_DIR = `<baseOutputDirectory>/model/`
- AIP_CHECKPOINT_DIR = `<baseOutputDirectory>/checkpoints/`
- AIP_TENSORBOARD_LOG_DIR = `<baseOutputDirectory>/logs/`

就支援 HyperparameterTuningJob 之 Trial 的 CustomJob 而言：

- AIP_MODEL_DIR = `<baseOutputDirectory>/<trial_id>/model/`
- AIP_CHECKPOINT_DIR = `<baseOutputDirectory>/<trial_id>/checkpoints/`
- AIP_TENSORBOARD_LOG_DIR = `<baseOutputDirectory>/<trial_id>/logs/`
`protectedArtifactLocationId` `string` 儲存受保護構件的位置識別碼，例如 us-central1。只有在位置與 CustomJob 位置不同時才填寫。支援的位置清單：<https://cloud.google.com/vertex-ai/docs/general/locations>
`tensorboard` `string` 選填。此 CustomJob 將上傳 Tensorboard 記錄檔的 Agent Platform `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tensorboards#Tensorboard` 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}`
`enableWebAccess` `boolean` 選填。是否要讓 Agent Platform 為訓練容器啟用[互動式殼層存取](https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell)。

如果設為 `true`，您可以透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs#CustomJob.FIELDS.web_access_uris` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies.trials#Trial.FIELDS.web_access_uris`（位於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs#HyperparameterTuningJob.FIELDS.trials` 內）所提供的 URI 存取互動式殼層。
`enableDashboardAccess` `boolean` 選填。是否要讓 Agent Platform 啟用訓練主容器中自訂資訊主頁的存取權。

如果設為 `true`，您可以透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs#CustomJob.FIELDS.web_access_uris` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies.trials#Trial.FIELDS.web_access_uris`（位於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs#HyperparameterTuningJob.FIELDS.trials` 內）所提供的 URI 存取資訊主頁。
`experiment` `string` 選填。與此作業相關聯的實驗。格式：`projects/{project}/locations/{location}/metadataStores/{metadataStores}/contexts/{experiment-name}`
`experimentRun` `string` 選填。與此作業相關聯的實驗執行。格式：`projects/{project}/locations/{location}/metadataStores/{metadataStores}/contexts/{experiment-name}-{experiment-run-name}`
`models[]` `string` 選填。要為其產生構件 URI 對應的模型資源名稱。僅適用於部分 Google 提供的自訂作業。格式：`projects/{project}/locations/{location}/models/{model}`

若要擷取模型的特定版本，請一併提供版本識別碼或版本別名。範例：`projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden`。如果未指定版本識別碼或別名，則會傳回 "default" 版本。"default" 版本別名是為模型的第一個版本建立的，之後可以移至其他版本。預設版本只會有一個。

| JSON 表示法 |
|---|
| ``` { "persistentResourceId": string, "workerPoolSpecs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#WorkerPoolSpec`) } ], "scheduling": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#Scheduling`) }, "serviceAccount": string, "network": string, "reservedIpRanges": [ string ], "pscInterfaceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PscInterfaceConfig`) }, "baseOutputDirectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`) }, "protectedArtifactLocationId": string, "tensorboard": string, "enableWebAccess": boolean, "enableDashboardAccess": boolean, "experiment": string, "experimentRun": string, "models": [ string ] } ``` |

## WorkerPoolSpec

代表作業中工作站集區的規格。
欄位 `machineSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec`)`` 選填。不可變更。單一機器的規格。
`replicaCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。此工作站集區要使用的工作站複本數量。
`nfsMounts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#NfsMount`)`` 選填。NFS 掛接規格清單。
`lustreMounts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#LustreMount`)`` 選填。Lustre 掛接清單。
`diskSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#DiskSpec`)`` 磁碟規格。
`task` `Union type` 要在此工作站集區中執行的自訂工作。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`containerSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ContainerSpec`)`` 自訂容器工作。
`pythonPackageSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PythonPackageSpec`)`` Python 套件工作。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec`) }, "replicaCount": string, "nfsMounts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#NfsMount`) } ], "lustreMounts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#LustreMount`) } ], "diskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#DiskSpec`) }, // task "containerSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ContainerSpec`) }, "pythonPackageSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PythonPackageSpec`) } // Union type } ``` |

## PythonPackageSpec

Python 套件程式碼的規格。
欄位 `executorImageUri` `string` 必填。Artifact Registry 中將執行所提供 Python 套件的容器映像檔 URI。Agent Platform 提供多種預先安裝套件的執行器映像檔，以滿足使用者的各種使用案例。請參閱[訓練用預先建置容器](https://cloud.google.com/vertex-ai/docs/training/pre-built-containers)清單。您必須使用此清單中的映像檔。
`packageUris[]` `string` 必填。Python 套件檔案（即訓練程式及其相依套件）的 Google Cloud Storage 位置。套件 URI 數量上限為 100 個。
`pythonModule` `string` 必填。安裝套件後要執行的 Python 模組名稱。
`args[]` `string` 要傳遞給 Python 工作的命令列引數。
`env[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/EnvVar`)`` 要傳遞給 Python 模組的環境變數。上限為 100 個。

| JSON 表示法 |
|---|
| ``` { "executorImageUri": string, "packageUris": [ string ], "pythonModule": string, "args": [ string ], "env": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/EnvVar`) } ] } ``` |

## MachineSpec

單一機器的規格。
欄位 `machineType` `string` 不可變更。機器類型。

請參閱[預測支援的機器類型清單](https://cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute#machine-types)

請參閱[自訂訓練支援的機器類型清單](https://cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute#machine-types)。

就 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#DeployedModel` 而言，此欄位為選填，預設值為 `n1-standard-2`。就 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob` 而言，或做為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#WorkerPoolSpec` 的一部分時，此欄位為必填。
`acceleratorType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AcceleratorType`)`` 不可變更。可依 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec.FIELDS.accelerator_count` 附加至機器的加速器類型。
`acceleratorCount` `integer` 要附加至機器的加速器數量。

就[加速器最佳化機器類型](https://cloud.google.com/compute/docs/accelerator-optimized-machines)而言，配備 N 個 GPU 的機器可將 acceleratorCount 設為 1 到 N。如果 acceleratorCount 小於或等於 N / 2，Agent Platform 會將模型的複本共同排程至同一部 VM，以節省成本。

例如，如果機器類型是 a3-highgpu-8g（配備 8 個 H100 GPU），可將 acceleratorCount 設為 1 到 8。如果 acceleratorCount 是 1、2、3 或 4，Agent Platform 會將模型的 8、4、2 或 2 個複本共同排程至同一部 VM，以節省成本。

共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給 VM 上的複本。例如，可以預期在 8 GPU 的 VM 中要求 2 個 GPU 的共同排程複本，會獲得該 VM 的 CPU、記憶體與儲存空間的 25%。

請注意，此功能與 \[multihostGpuNodeCount\]\[\]不相容。設定 multihostGpuNodeCount 時，不會啟用共同排程。
`gpuPartitionSize` `string` 選填。不可變更。Nvidia GPU 分割區大小。

指定時，要求的加速器會分割為較小的 GPU 分割區。例如，如果要求 8 個 NVIDIA A100 GPU 單元，且 gpuPartitionSize="1g.10gb"，服務會建立 8 個 \* 7 = 56 個分割的 MIG 執行個體。

分割區大小必須是要求的加速器支援的值。可用分割區大小請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions)。

如果設定此欄位，應將 acceleratorCount 設為 1。
`tpuTopology` `string` 不可變更。TPU 的拓撲。對應 GKE 提供的 TPU 拓撲。（範例：tpuTopology: "2x2x1"）。
`reservationAffinity` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何使用預留資源的設定。

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#ReservationAffinity`) } } ``` |

## ReservationAffinity

ReservationAffinity 可用來設定 Agent Platform 資源（例如 DeployedModel），使其 Compute Engine 資源取自共用預留資源，或完全取自隨需容量。
欄位 `reservationAffinityType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Type`)`` 必填。指定預留親和性類型。
`key` `string` 選填。對應預留資源的標籤鍵。若要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 做為鍵，並將您的預留名稱指定為其值。
`values[]` `string` 選填。對應預留資源的標籤值。必須是預留、預留區塊或預留子區塊的資源名稱。

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Type`), "key": string, "values": [ string ] } ``` |

## NfsMount

代表要掛接的網路檔案系統（NFS）掛接設定。
欄位 `server` `string` 必填。NFS 伺服器的 IP 位址。
`path` `string` 必填。從 NFS 伺服器匯出的來源路徑。必須以 '/' 開頭，與 IP 位址合併後，以 `server:path` 的形式表示來源掛接路徑。
`mountPoint` `string` 必填。目的地掛接路徑。NFS 會為使用者掛接在 /mnt/nfs/ 下。

| JSON 表示法 |
|---|
| ``` { "server": string, "path": string, "mountPoint": string } ``` |

## LustreMount

代表 Lustre 檔案系統的掛接設定。
欄位 `instanceIp` `string` 必填。Lustre 執行個體的 IP 位址。
`volumeHandle` `string` 必填。Lustre 磁碟區的唯一識別碼。
`filesystem` `string` 必填。Lustre 檔案系統的名稱。
`mountPoint` `string` 必填。目的地掛接路徑。Lustre 檔案系統會為使用者掛接在 /mnt/lustre/ 下。

| JSON 表示法 |
|---|
| ``` { "instanceIp": string, "volumeHandle": string, "filesystem": string, "mountPoint": string } ``` |

## DiskSpec

代表磁碟選項的規格。
欄位 `bootDiskType` `string` 開機磁碟的類型。非 A3U 機器預設值為 "pd-ssd"，A3U 機器預設值為 "hyperdisk-balanced"。有效值："pd-ssd"（Persistent Disk 固態硬碟）、"pd-standard"（Persistent Disk 傳統硬碟）或 "hyperdisk-balanced".
`bootDiskSizeGb` `integer` 開機磁碟的大小，單位為 GB（預設為 100GB）。

| JSON 表示法 |
|---|
| ``` { "bootDiskType": string, "bootDiskSizeGb": integer } ``` |

## Scheduling

與自訂作業排隊及排程相關的所有參數。
欄位 `timeout` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。作業的最長執行時間。預設為 7 天。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`.
`restartJobOnWorkerRestart` `boolean` 選填。如果工作站重新啟動，會重新啟動整個 CustomJob。此功能可用於無法因應工作站離開與加入作業的分散式訓練作業。
`strategy` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Strategy`)`` 選填。決定要使用哪種排程策略。
`disableRetries` `boolean` 選填。指出作業開始執行後，是否應針對內部錯誤重試。如果為 true，會覆寫 `Scheduling.restart_job_on_worker_restart` 為 false。
`maxWaitDuration` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。如果排程策略設為 \[Strategy.DWS_FLEX_START\]，這是作業等待要求資源佈建的最長持續時間。如果設為 0，作業會無限期等待。預設為 24 小時。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`.

| JSON 表示法 |
|---|
| ``` { "timeout": string, "restartJobOnWorkerRestart": boolean, "strategy": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Strategy`), "disableRetries": boolean, "maxWaitDuration": string } ``` |

## PscInterfaceConfig

PSC-I 的設定。
欄位 `networkAttachment` `string` 選填。要附加至區域與使用者專案內資源的 Compute Engine [network attachment](https://cloud.google.com/vpc/docs/about-network-attachments) 名稱。若要指定此欄位，您必須已[建立網路附加元件](https://cloud.google.com/vpc/docs/create-manage-network-attachments#create-network-attachments)。此欄位僅用於使用 PSC-I 的資源。
`dnsPeeringConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#DnsPeeringConfig`)`` 選填。DNS 對接設定。指定時，Agent Platform 會嘗試在租戶專案 VPC 中設定 DNS 對接區域，使用目標網路的 Cloud DNS 解析指定的網域。使用者必須在目標專案上將 dns.peer 角色授予 Agent Platform 服務代理。

| JSON 表示法 |
|---|
| ``` { "networkAttachment": string, "dnsPeeringConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#DnsPeeringConfig`) } ] } ``` |

## DnsPeeringConfig

DNS 對接設定。這些設定用於在 Vertex 租戶專案 VPC 中建立 DNS 對接區域，讓託管在目標網路 Cloud DNS 中、指定網域內的記錄可以解析。
欄位 `domain` `string` 必填。要對接的區域之 DNS 名稱尾碼，例如 "my-internal-domain.corp."。必須以句點結尾。
`targetProject` `string` 必填。託管包含 'domain' 之 Cloud DNS 代管區域的專案識別碼。Agent Platform 服務代理需要此專案上的 dns.peer 角色。
`targetNetwork` `string` 必填。targetProject 中可看見 'domain' 所指定 DNS 區域的 VPC 網路名稱。

| JSON 表示法 |
|---|
| ``` { "domain": string, "targetProject": string, "targetNetwork": string } ``` |

## GcsDestination

要寫入輸出的 Google Cloud Storage 位置。
欄位 `outputUriPrefix` `string` 必填。輸出目錄的 Google Cloud Storage URI。如果 URI 不是以 '/' 結尾，會自動附加 '/'。如果目錄不存在，會予以建立。

| JSON 表示法 |
|---|
| ``` { "outputUriPrefix": string } ``` |