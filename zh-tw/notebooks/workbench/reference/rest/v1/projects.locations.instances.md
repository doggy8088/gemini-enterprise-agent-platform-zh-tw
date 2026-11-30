---
title: "執行個體"
original_title: "Instance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances"
lastmod: "2026-10-05T21:31:02+00:00"
---

## 資源：Instance

筆記本執行個體的定義。

| JSON representation |
|---|
| ``` { "name": string, "postStartupScript": string, "proxyUri": string, "instanceOwners": [ string ], "serviceAccount": string, "serviceAccountScopes": [ string ], "machineType": string, "acceleratorConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#AcceleratorConfig`) }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#State`), "installGpuDriver": boolean, "customGpuDriverPath": string, "bootDiskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#DiskType`), "bootDiskSizeGb": string, "dataDiskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#DiskType`), "dataDiskSizeGb": string, "noRemoveDataDisk": boolean, "diskEncryption": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#DiskEncryption`), "kmsKey": string, "disks": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Disk`) } ], "shieldedInstanceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#ShieldedInstanceConfig`) }, "noPublicIp": boolean, "noProxyAccess": boolean, "network": string, "subnet": string, "labels": { string: string, ... }, "metadata": { string: string, ... }, "tags": [ string ], "upgradeHistory": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#UpgradeHistoryEntry`) } ], "nicType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#NicType`), "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#ReservationAffinity`) }, "creator": string, "canIpForward": boolean, "createTime": string, "updateTime": string, "instanceMigrationEligibility": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#InstanceMigrationEligibility`) }, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "vmImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/VmImage`) }, "containerImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ContainerImage`) } // 互斥欄位結束。 "migrated": boolean } ``` |

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 此筆記本執行個體的名稱。格式： `projects/{projectId}/locations/{location}/instances/{instanceId}` |
| `postStartupScript` | `string` 指向 Bash 指令碼的路徑，該指令碼會在筆記本執行個體完全啟動後自動執行。路徑必須是網址或 Cloud Storage 路徑（`gs://path-to-file/file-name`）。 |
| `proxyUri` | `string` 僅供輸出。 用於存取 Jupyter 筆記本的 Proxy 端點。 |
| `instanceOwners[]` | `string` 僅輸入。 建立後此執行個體的擁有者。格式：`alias@example.com`。目前僅支援一位擁有者。如未指定，VM 執行個體服務帳戶的所有服務帳戶使用者皆可使用此執行個體。 |
| `serviceAccount` | `string` 此執行個體上的服務帳戶，可存取其他 Google Cloud 服務。您可以使用同一專案內的任何服務帳戶，但必須具備服務帳戶使用者權限才能使用此執行個體。如未指定，則使用 [Compute Engine 預設服務帳戶](https://cloud.google.com/compute/docs/access/service-accounts#default_service_account)。 |
| `serviceAccountScopes[]` | `string` 選用。 要納入 Compute Engine 執行個體的服務帳戶範圍 URI。如未指定，則定義下列[範圍](https://cloud.google.com/compute/docs/access/service-accounts#accesscopesiam)：- <https://www.googleapis.com/auth/cloud-platform> - <https://www.googleapis.com/auth/userinfo.email> 如未使用預設範圍，您至少需要：<https://www.googleapis.com/auth/compute> |
| `machineType` | `string` 必要。 此執行個體的 [Compute Engine 機器類型](https://cloud.google.com/compute/docs/machine-resource)。 |
| `acceleratorConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#AcceleratorConfig`)`` 此執行個體使用的硬體加速器。如使用加速器，請確認您的設定具備[足夠的 vCPU 與記憶體，可支援您選取的 `machineType`](https://cloud.google.com/compute/docs/gpus/#gpus-list)。 |
| `state` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#State`)`` 僅供輸出。 此執行個體的狀態。 |
| `installGpuDriver` | `boolean` 終端使用者是否授權 Google Cloud 在此執行個體上安裝 GPU 驅動程式。如這個欄位為空或設為 false，則不會安裝 GPU 驅動程式。僅適用於具備 GPU 的執行個體。 |
| `customGpuDriverPath` | `string` 指定存放 GPU 驅動程式的自訂 Cloud Storage 路徑。如未指定，我們會自動從官方 GPU 驅動程式中選擇。 |
| `bootDiskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#DiskType`)`` 僅輸入。 附加至此執行個體的開機磁碟類型，預設為標準持續性磁碟（`PD_STANDARD`）。 |
| `bootDiskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅輸入。 附加至此執行個體的開機磁碟大小（GB），上限為 64000 GB（64 TB）。建議最小值為 100 GB。如未指定，預設為 100。 |
| `dataDiskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#DiskType`)`` 僅輸入。 附加至此執行個體的資料磁碟類型，預設為標準持續性磁碟（`PD_STANDARD`）。 |
| `dataDiskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅輸入。 附加至此執行個體的資料磁碟大小（GB），上限為 64000 GB（64 TB）。您可以根據筆記本與資料的大小選擇資料磁碟大小。如未指定，預設為 100。 |
| `noRemoveDataDisk` | `boolean` 僅輸入。 如為 true，刪除執行個體時不會自動刪除資料磁碟。 |
| `diskEncryption` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#DiskEncryption`)`` 僅輸入。 開機磁碟與資料磁碟使用的磁碟加密方法，預設為 GMEK。 |
| `kmsKey` | `string` 僅輸入。 用於加密磁碟的 KMS 金鑰，僅在 diskEncryption 為 CMEK 時適用。格式：`projects/{projectId}/locations/{location}/keyRings/{key_ring_id}/cryptoKeys/{key_id}`。進一步瞭解[使用自己的加密金鑰](https://docs.cloud.google.com/kms/docs/quickstart)。 |
| `disks[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Disk`)`` 僅供輸出。 附加至筆記本執行個體的磁碟。 |
| `shieldedInstanceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#ShieldedInstanceConfig`)`` 選用。 Shielded VM 設定。[使用支援的 Shielded VM 功能的映像檔](https://cloud.google.com/compute/docs/instances/modifying-shielded-vm)。 |
| `noPublicIp` | `boolean` 如為 true，不會為此執行個體指派外部 IP。 |
| `noProxyAccess` | `boolean` 如為 true，筆記本執行個體將不會向 Proxy 註冊。 |
| `network` | `string` 此執行個體所在的 VPC 名稱。格式： `projects/{projectId}/global/networks/{network_id}` |
| `subnet` | `string` 此執行個體所在的子網路名稱。格式： `projects/{projectId}/regions/{region}/subnetworks/{subnetwork_id}` |
| `labels` | `map (key: string, value: string)` 要套用至此執行個體的標籤。之後可透過 setLabels 方法修改。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `metadata` | `map (key: string, value: string)` 要套用至此執行個體的自訂中繼資料。例如，如要指定用於自動備份的 Cloud Storage 值區，可以使用 `gcs-data-bucket` 中繼資料標記。格式：`"--metadata=gcs-data-bucket=BUCKET"`。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `tags[]` | `string` 選用。 要新增至執行階段的 Compute Engine 網路標記（請參閱[新增網路標記](https://cloud.google.com/vpc/docs/add-remove-network-tags)）。 |
| `upgradeHistory[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#UpgradeHistoryEntry`)`` 此執行個體的升級記錄。 |
| `nicType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#NicType`)`` 選用。 此介面要使用的 vNIC 類型。可能是 gVNIC 或 VirtioNet。 |
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#ReservationAffinity`)`` 選用。 選用的預留親和性。設定這個欄位會將指定的[區域 Compute 預留容量](https://cloud.google.com/compute/docs/instances/reserving-zonal-resources)套用至此筆記本執行個體。 |
| `creator` | `string` 僅供輸出。 傳送原始 instances.create 請求的實體電子郵件地址。 |
| `canIpForward` | `boolean` 選用。 是否啟用 IP 轉送的旗標，預設為 false/關閉。<https://cloud.google.com/vpc/docs/using-routes#canipforward> |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 執行個體建立時間。 使用 RFC 3339，產生的輸出一定會以 Z 為標準時間，並使用 0、3、6 或 9 位小數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 執行個體更新時間。 使用 RFC 3339，產生的輸出一定會以 Z 為標準時間，並使用 0、3、6 或 9 位小數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `instanceMigrationEligibility` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#InstanceMigrationEligibility`)`` 僅供輸出。 檢查從 UmN 遷移至 WbI 的可行性。 |
| 環境類型；可以是 VM 映像檔或容器映像檔。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： ||
| `vmImage` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/VmImage`)`` 使用 Compute Engine VM 映像檔啟動筆記本執行個體。 |
| `containerImage` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ContainerImage`)`` 使用容器映像檔啟動筆記本執行個體。 |
| 互斥欄位結束。 ||
| `migrated` | `boolean` 僅供輸出。 布林值，表示此筆記本是否已遷移至 Workbench 執行個體 |

## AcceleratorConfig

硬體加速器的定義。請注意，並非 `type` 與 `coreCount` 的所有組合都有效。請參閱 [Compute Engine 上的 GPU](https://cloud.google.com/compute/docs/gpus/#gpus-list) 找出有效組合。不支援 TPU。

| JSON representation |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#AcceleratorType`), "coreCount": string } ``` |

| Fields ||
|---|---|
| `type` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#AcceleratorType`)`` 此加速器的類型。 |
| `coreCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 此加速器的核心數量。 |

## AcceleratorType

可用於此執行個體的硬體加速器類型定義。

| Enums ||
|---|---|
| `ACCELERATOR_TYPE_UNSPECIFIED` | 未指定加速器類型。 |
| `NVIDIA_TESLA_K80` | 加速器類型為 Nvidia Tesla K80。 |
| `NVIDIA_TESLA_P100` | 加速器類型為 Nvidia Tesla P100。 |
| `NVIDIA_TESLA_V100` | 加速器類型為 Nvidia Tesla V100。 |
| `NVIDIA_TESLA_P4` | 加速器類型為 Nvidia Tesla P4。 |
| `NVIDIA_TESLA_T4` | 加速器類型為 Nvidia Tesla T4。 |
| `NVIDIA_TESLA_A100` | 加速器類型為 Nvidia Tesla A100。 |
| `NVIDIA_L4` | 加速器類型為 Nvidia Tesla L4。 |
| `NVIDIA_A100_80GB` | 加速器類型為 Nvidia Tesla A100 80GB。 |
| `NVIDIA_TESLA_T4_VWS` | 加速器類型為 NVIDIA Tesla T4 虛擬工作站。 |
| `NVIDIA_TESLA_P100_VWS` | 加速器類型為 NVIDIA Tesla P100 虛擬工作站。 |
| `NVIDIA_TESLA_P4_VWS` | 加速器類型為 NVIDIA Tesla P4 虛擬工作站。 |
| `NVIDIA_H100_80GB` | 加速器類型為 NVIDIA H100 80GB。 |
| `NVIDIA_H100_MEGA_80GB` | 加速器類型為 NVIDIA H100 Mega 80GB。 |
| `TPU_V2` | （即將推出）加速器類型為 TPU V2。 |
| `TPU_V3` | （即將推出）加速器類型為 TPU V3。 |

## State

此執行個體的狀態定義。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定狀態。 |
| `STARTING` | 控制邏輯正在啟動執行個體。 |
| `PROVISIONING` | 控制邏輯正在安裝必要的架構，並向筆記本 Proxy 註冊執行個體 |
| `ACTIVE` | 執行個體正在執行。 |
| `STOPPING` | 控制邏輯正在停止執行個體。 |
| `STOPPED` | 執行個體已停止。 |
| `DELETED` | 執行個體已刪除。 |
| `UPGRADING` | 執行個體正在升級。 |
| `INITIALIZING` | 執行個體正在建立。 |
| `REGISTERING` | 執行個體正在註冊。 |
| `SUSPENDING` | 執行個體正在暫停。 |
| `SUSPENDED` | 執行個體已暫停。 |

## DiskType

筆記本執行個體可用的磁碟類型。

| Enums ||
|---|---|
| `DISK_TYPE_UNSPECIFIED` | 未設定磁碟類型。 |
| `PD_STANDARD` | 標準持續性磁碟類型。 |
| `PD_SSD` | SSD 持續性磁碟類型。 |
| `PD_BALANCED` | 平衡持續性磁碟類型。 |
| `PD_EXTREME` | 極致持續性磁碟類型。 |

## DiskEncryption

磁碟加密選項的定義。

| Enums ||
|---|---|
| `DISK_ENCRYPTION_UNSPECIFIED` | 未指定磁碟加密。 |
| `GMEK` | 使用 Google 代管加密金鑰加密開機磁碟。 |
| `CMEK` | 使用客戶代管加密金鑰加密開機磁碟。 |

## Disk

附加至執行個體的磁碟資源。

| JSON representation |
|---|
| ``` { "autoDelete": boolean, "boot": boolean, "deviceName": string, "diskSizeGb": string, "guestOsFeatures": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#GuestOsFeature`) } ], "index": string, "interface": string, "kind": string, "licenses": [ string ], "mode": string, "source": string, "type": string } ``` |

| Fields ||
|---|---|
| `autoDelete` | `boolean` 表示刪除執行個體時是否會自動刪除磁碟（但磁碟從執行個體卸離時不會刪除）。 |
| `boot` | `boolean` 表示這是開機磁碟。虛擬機器會將磁碟的第一個分割區用於根檔案系統。 |
| `deviceName` | `string` 表示您自行選擇的專屬裝置名稱，該名稱會反映至執行個體內執行的 Linux 作業系統的 `/dev/disk/by-id/google-*` 樹狀結構。 此名稱可用於從執行個體內部參照裝置，以進行掛接、調整大小等操作。 如未指定，伺服器會選擇預設裝置名稱套用至此磁碟，格式為 persistent-disk-x，其中 x 是由 Google Compute Engine 指派的數字。此欄位僅適用於持續性磁碟。 |
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示磁碟大小，以二進位 GB 計。 |
| `guestOsFeatures[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#GuestOsFeature`)`` 表示要在客體作業系統上啟用的功能清單。僅適用於可開機映像檔。請參閱「啟用客體作業系統功能」，查看可用選項清單。 |
| `index` | `string (https://developers.google.com/discovery/v1/type-format format)` 此磁碟的零起始索引，其中 0 保留給開機磁碟。如執行個體附加了多個磁碟，每個磁碟都會有專屬的索引編號。 |
| `interface` | `string` 表示附加此磁碟要使用的磁碟介面，可為 SCSI 或 NVME。預設為 SCSI。 持續性磁碟一律必須使用 SCSI，如嘗試以 SCSI 以外的格式附加持續性磁碟，請求將會失敗。 本機 SSD 可使用 NVME 或 SCSI。如需瞭解 SCSI 相較於 NVMe 的效能特性，請參閱「本機 SSD 效能」。 有效值：- `NVME` - `SCSI` |
| `kind` | `string` 資源類型。附加磁碟一律為 compute#attachedDisk。 |
| `licenses[]` | `string` 公開可見授權的清單。保留供 Google 使用。授權代表公開映像檔與市集映像檔的帳務與彙總用量資料。 |
| `mode` | `string` 附加此磁碟的模式，可為 `READ_WRITE` 或 `READ_ONLY`。如未指定，預設以 `READ_WRITE` 模式附加磁碟。 有效值：- `READ_ONLY` - `READ_WRITE` |
| `source` | `string` 表示指向現有持續性磁碟資源的有效部分或完整網址。 |
| `type` | `string` 表示磁碟類型，可為 `SCRATCH` 或 `PERSISTENT`。 有效值：- `PERSISTENT` - `SCRATCH` |

## GuestOsFeature

開機磁碟的客體 OS 功能。

| JSON representation |
|---|
| ``` { "type": string } ``` |

| Fields ||
|---|---|
| `type` | `string` 支援功能的 ID。請參閱「啟用客體作業系統功能」，查看可用選項清單。 有效值：- `FEATURE_TYPE_UNSPECIFIED` - `MULTI_IP_SUBNET` - `SECURE_BOOT` - `UEFI_COMPATIBLE` - `VIRTIO_SCSI_MULTIQUEUE` - `WINDOWS` |

## ShieldedInstanceConfig

一組 Shielded Instance 選項。請參閱[使用支援的 Shielded VM 功能的映像檔](https://cloud.google.com/compute/docs/instances/modifying-shielded-vm)。並非所有組合都有效。

| JSON representation |
|---|
| ``` { "enableSecureBoot": boolean, "enableVtpm": boolean, "enableIntegrityMonitoring": boolean } ``` |

| Fields ||
|---|---|
| `enableSecureBoot` | `boolean` 定義執行個體是否啟用安全開機功能。安全開機可驗證所有開機元件的數位簽章，並在簽章驗證失敗時停止開機程序，藉此協助確保系統僅執行經驗證的軟體。預設為停用。 |
| `enableVtpm` | `boolean` 定義執行個體是否啟用 vTPM。預設為啟用。 |
| `enableIntegrityMonitoring` | `boolean` 定義執行個體是否啟用完整性監控。啟用後可監控執行個體開機完整性並加以證明。證明是依據完整性政策基準進行。此基準最初是在建立執行個體時，從隱含信任的開機映像檔衍生而來。預設為啟用。 |

## UpgradeHistoryEntry

VM 映像檔升級記錄的項目。

| JSON representation |
|---|
| ``` { "snapshot": string, "vmImage": string, "containerImage": string, "framework": string, "version": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#State_1`), "createTime": string, "targetImage": string, "action": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Action`), "targetVersion": string } ``` |

| Fields ||
|---|---|
| `snapshot` | `string` 此筆記本執行個體升級前開機磁碟的快照。 |
| `vmImage` | `string` 此執行個體升級前的 VM 映像檔。 |
| `containerImage` | `string` 此執行個體升級前的容器映像檔。 |
| `framework` | `string` 此筆記本執行個體的架構。 |
| `version` | `string` 此筆記本執行個體升級前的版本。 |
| `state` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#State_1`)`` 此執行個體升級記錄項目的狀態。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 建立此執行個體升級記錄項目的時間。 使用 RFC 3339，產生的輸出一定會以 Z 為標準時間，並使用 0、3、6 或 9 位小數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `targetImage (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！目標 VM 映像檔。格式： `ainotebooks-vm/project/image-name/name`. |
| `action` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Action`)`` 動作。Rolloback 或 Upgrade。 |
| `targetVersion` | `string` 目標 VM 版本，例如 m63。 |

## State

此升級記錄項目的狀態定義。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定狀態。 |
| `STARTED` | 執行個體升級已開始。 |
| `SUCCEEDED` | 執行個體升級已成功。 |
| `FAILED` | 執行個體升級已失敗。 |

## Action

此升級記錄項目的操作定義。

| Enums ||
|---|---|
| `ACTION_UNSPECIFIED` | 未指定操作。 |
| `UPGRADE` | 升級。 |
| `ROLLBACK` | 復原。 |

## NicType

vNIC 驅動程式的類型。預設應為 UNSPECIFIED_NIC_TYPE。

| Enums ||
|---|---|
| `UNSPECIFIED_NIC_TYPE` | 未指定類型。 |
| `VIRTIO_NET` | VIRTIO |
| `GVNIC` | GVNIC |

## ReservationAffinity

用於取用區域預留容量的預留親和性。

| JSON representation |
|---|
| ``` { "consumeReservationType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Type`), "key": string, "values": [ string ] } ``` |

| Fields ||
|---|---|
| `consumeReservationType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Type`)`` 選用。 要取用的預留容量類型 |
| `key` | `string` 選用。 對應預留容量資源的標籤鍵。 |
| `values[]` | `string` 選用。 對應預留容量資源的標籤值。 |

## Type

表示是否要從預留容量取用容量。

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設類型。 |
| `NO_RESERVATION` | 不取用任何已配置的容量。 |
| `ANY_RESERVATION` | 取用任何可用的預留容量。 |
| `SPECIFIC_RESERVATION` | 必須取用特定預留容量。必須指定鍵值欄位，以指定預留容量。 |

## InstanceMigrationEligibility

InstanceMigrationEligibility 代表從 UmN 遷移至 WbI 的可行性資訊。

| JSON representation |
|---|
| ``` { "warnings": [ enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Warning`) ], "errors": [ enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Error`) ] } ``` |

| Fields ||
|---|---|
| `warnings[]` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Warning`)`` 僅供輸出。 遷移期間，某些設定將採用預設值。 |
| `errors[]` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Error`)`` 僅供輸出。 某些設定會使 UmN 不符合自動遷移資格。需要手動遷移。 |

## Warning

遷移警告訊息表示遷移期間某些設定將採用預設值。

| Enums ||
|---|---|
| `WARNING_UNSPECIFIED` | 預設類型。 |
| `UNSUPPORTED_MACHINE_TYPE` | 此 UmN 使用 WbI 不支援的機器類型。將以預設機器類型 e2-standard-4 進行遷移。使用者可在遷移後變更機器類型。 |
| `UNSUPPORTED_ACCELERATOR_TYPE` | 此 UmN 使用 WbI 不支援的加速器類型。遷移時將不含加速器。使用者可在遷移後附加加速器。 |
| `UNSUPPORTED_OS` | 此 UmN 使用 WbI 不支援的作業系統（例如 Debian 10、Ubuntu）。在 WbI 中將以 Debian 11 取代。 |
| `NO_REMOVE_DATA_DISK` | 此 UmN 設定了 noRemoveDataDisk，WbI 已不再提供此功能。 |
| `GCS_BACKUP` | 此 UmN 設定了 Cloud Storage 備份功能，WbI 已不再提供此功能。 |
| `POST_STARTUP_SCRIPT` | 此 UmN 設定了啟動後指令碼。請視需要為遷移提供 `postStartupScriptOption`。 |

## Error

遷移錯誤訊息表示某些設定會使 UmN 不符合自動遷移資格。需要手動遷移。

| Enums ||
|---|---|
| `ERROR_UNSPECIFIED` | 預設類型。 |
| `DATAPROC_HUB` | 此 UmN 使用 Dataproc Hub，無法遷移。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/create` | 在指定專案與位置中建立新的執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/delete` | 刪除單一執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/diagnose` | 針對指定執行個體建立診斷檔案並執行診斷工具。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/get` | 取得單一執行個體的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/getIamPolicy` | 取得資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/getInstanceHealth` | 檢查筆記本執行個體是否健康。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/isUpgradeable` | 檢查筆記本執行個體是否可升級。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/list` | 列出指定專案與位置中的執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/migrate` | 將現有的使用者代管筆記本遷移至 Workbench 執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/register` | 將現有的舊版筆記本執行個體註冊至 Notebooks API 伺服器。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/report` | 允許筆記本執行個體向 Notebooks API 伺服器回報最新的執行個體資訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/reset` | 重設筆記本執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/rollback` | 將筆記本執行個體復原至先前版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setAccelerator` | 更新單一執行個體的客體加速器。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setIamPolicy` | 設定指定資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setLabels` | 取代執行個體的所有標籤。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setMachineType` | 更新單一執行個體的機器類型。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/start` | 啟動筆記本執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/stop` | 停止筆記本執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateConfig` | 更新筆記本執行個體設定。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateMetadataItems` | 為執行個體新增／更新中繼資料項目。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateShieldedInstanceConfig` | 更新單一執行個體的 Shielded 執行個體設定。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/upgrade` | 將筆記本執行個體升級至最新版本。 |