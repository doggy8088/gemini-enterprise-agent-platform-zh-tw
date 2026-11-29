---
title: "資源：Runtime"
original_title: "Resource: Runtime"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes"
lastmod: "2026-10-05T21:26:38+00:00"
---

## 資源：Runtime

受管理筆記本執行個體的 Runtime 定義。

| JSON representation |
|---|
| ``` { "name": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#State`), "healthState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#HealthState`), "accessConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeAccessConfig`) }, "softwareConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeSoftwareConfig`) }, "metrics": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeMetrics`) }, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "runtimeMigrationEligibility": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeMigrationEligibility`) }, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "virtualMachine": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#VirtualMachine`) } // End of mutually exclusive fields. "migrated": boolean } ``` |

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。Runtime 的資源名稱。 Format: `projects/{project}/locations/{location}/runtimes/{runtimeId}` |
| `state` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#State`)`` 僅供輸出。Runtime 狀態。 |
| `healthState` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#HealthState`)`` 僅供輸出。Runtime healthState。 |
| `accessConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeAccessConfig`)`` 存取 Runtime 的設定。 |
| `softwareConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeSoftwareConfig`)`` Runtime 內部軟體的設定。 |
| `metrics` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeMetrics`)`` 僅供輸出。包含 Runtime 常駐程式指標，例如服務狀態與 JupyterLab 統計資料。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Runtime 建立時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Runtime 更新時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`. |
| `labels` | `map (key: string, value: string)` 選用。要與此受管理筆記本或 Runtime 建立關聯的標籤。標籤**鍵**必須包含 1 至 63 個字元，且必須符合 [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)。標籤**值**可以為空，但若有提供，必須包含 1 至 63 個字元，且必須符合 [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)。一個叢集最多只能關聯 32 個標籤。 一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `runtimeMigrationEligibility` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeMigrationEligibility`)`` 僅供輸出。檢查從 GmN 遷移至 WbI 的可行性。 |
| Runtime 的類型；目前僅支援 Compute Engine VM。以下是互斥欄位清單。在回應中，最多只會有一個欄位被設定： ||
| `virtualMachine` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#VirtualMachine`)`` 使用 Compute Engine VM 映像檔啟動受管理筆記本執行個體。 |
| 互斥欄位結束。 ||
| `migrated` | `boolean` 僅供輸出。布林值，表示此筆記本是否已遷移至 Workbench Instance |

## VirtualMachine

使用虛擬機器進行運算的 Runtime。

| JSON representation |
|---|
| ``` { "instanceName": string, "instanceId": string, "virtualMachineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#VirtualMachineConfig`) } } ``` |

| Fields ||
|---|---|
| `instanceName` | `string` 僅供輸出。受管理 Compute Engine 執行個體的使用者友善名稱。 |
| `instanceId` | `string` 僅供輸出。受管理 Compute Engine 執行個體的專屬識別碼。 |
| `virtualMachineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#VirtualMachineConfig`)`` 虛擬機器設定。 |

## VirtualMachineConfig

虛擬機器的設定。

| JSON representation |
|---|
| ``` { "zone": string, "machineType": string, "containerImages": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ContainerImage`) } ], "dataDisk": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#LocalDisk`) }, "encryptionConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#EncryptionConfig`) }, "shieldedInstanceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeShieldedInstanceConfig`) }, "acceleratorConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeAcceleratorConfig`) }, "network": string, "subnet": string, "internalIpOnly": boolean, "tags": [ string ], "guestAttributes": { string: string, ... }, "metadata": { string: string, ... }, "labels": { string: string, ... }, "nicType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#NicType`), "reservedIpRange": string, "bootImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#BootImage`) } } ``` |

| Fields ||
|---|---|
| `zone` | `string` 僅供輸出。虛擬機器所在的區域。如果使用區域性請求，notebooks 服務會在對應的 Runtime 區域中挑選一個位置。在 get 請求中，zone 一定會出現。範例： \* `us-central1-b` |
| `machineType` | `string` 必填。Runtime 使用的 Compute Engine 機器類型。簡短名稱也有效。範例： \* `n1-standard-2` \* `e2-standard-8` |
| `containerImages[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ContainerImage`)`` 選用。使用容器映像檔清單，做為筆記本執行個體中的核心。 |
| `dataDisk` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#LocalDisk`)`` 必填。資料磁碟選項設定。 |
| `encryptionConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#EncryptionConfig`)`` 選用。虛擬機器資料磁碟的加密設定。 |
| `shieldedInstanceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeShieldedInstanceConfig`)`` 選用。Shielded VM 執行個體設定。 |
| `acceleratorConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeAcceleratorConfig`)`` 選用。此 Runtime 的 Compute Engine 加速器設定。 |
| `network` | `string` 選用。要用於機器通訊的 Compute Engine 網路。不得與子網路一併指定。如果 `network` 與 `subnet` 都未指定，則會使用專案的 "default" 網路（若存在）。完整網址或部分 URI。範例： - `https://www.googleapis.com/compute/v1/projects/[projectId]/global/networks/default` - `projects/[projectId]/global/networks/default` Runtime 是 Google 基礎架構內的受管理資源。Runtime 支援以下網路設定：- Google Managed Network（Network \& subnet 為空）- Consumer Project VPC（需要 network \& subnet）。需要設定 Private Service Access。- Shared VPC（需要 network \& subnet）。需要設定 Private Service Access。 |
| `subnet` | `string` 選用。要用於機器通訊的 Compute Engine 子網路。不得與 network 一併指定。完整網址或部分 URI 皆有效。範例： - `https://www.googleapis.com/compute/v1/projects/[projectId]/regions/us-east1/subnetworks/sub0` - `projects/[projectId]/regions/us-east1/subnetworks/sub0` |
| `internalIpOnly` | `boolean` 選用。如果為 true，Runtime 將只有內部 IP 位址。依預設，Runtime 不限於內部 IP 位址，每部 VM 都會獲派臨時外部 IP 位址。此 `internalIpOnly` 限制只能在已啟用子網路的網路上啟用，且所有相依元件都必須設定為無需外部 IP 位址即可存取。 |
| `tags[]` | `string` 選用。要加入 Runtime 的 Compute Engine 網路標籤（請參閱[新增網路標籤](https://cloud.google.com/vpc/docs/add-remove-network-tags)）。 |
| `guestAttributes` | `map (key: string, value: string)` 僅供輸出。Compute Engine 客體屬性（請參閱[專案與執行個體客體屬性](https://cloud.google.com/compute/docs/storing-retrieving-metadata#guestAttributes)）。 一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `metadata` | `map (key: string, value: string)` 選用。要加入虛擬機器的 Compute Engine 中繼資料項目（請參閱[專案與執行個體中繼資料](https://cloud.google.com/compute/docs/storing-retrieving-metadata#project_and_instance_metadata)）。 一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `labels` | `map (key: string, value: string)` 選用。要與此 Runtime 建立關聯的標籤。標籤**鍵**必須包含 1 至 63 個字元，且必須符合 [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)。標籤**值**可以為空，但若有提供，必須包含 1 至 63 個字元，且必須符合 [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)。一個叢集最多只能關聯 32 個標籤。 一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `nicType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#NicType`)`` 選用。此介面要使用的 vNIC 類型。可以是 gVNIC 或 VirtioNet。 |
| `reservedIpRange` | `string` 選用。保留 IP 範圍名稱用於 VPC 對等互連。如果已指派範圍*名稱*，子網路配置將會使用該名稱。範例： managed-notebooks-range-c PEERING_RANGE_NAME_3=managed-notebooks-range-c gcloud compute addresses create $PEERING_RANGE_NAME_3 \ --global \ --prefix-length=24 \ --description="Google Cloud Managed Notebooks Range 24 c" \ --network=$NETWORK \ --addresses=192.168.0.0 \ --purpose=VPC_PEERING 欄位值將為：`managed-notebooks-range-c` |
| `bootImage` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#BootImage`)`` 選用。用於 Runtime 可升級性的開機映像檔中繼資料。 |

## LocalDisk

本機連接磁碟資源。

| JSON representation |
|---|
| ``` { "autoDelete": boolean, "boot": boolean, "deviceName": string, "guestOsFeatures": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeGuestOsFeature`) } ], "index": integer, "initializeParams": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#LocalDiskInitializeParams`) }, "interface": string, "kind": string, "licenses": [ string ], "mode": string, "source": string, "type": string } ``` |

| Fields ||
|---|---|
| `autoDelete` | `boolean` 選用。僅供輸出。指定磁碟是否會在執行個體刪除時自動刪除（但不會在磁碟從執行個體卸離時刪除）。 |
| `boot` | `boolean` 選用。僅供輸出。表示這是開機磁碟。虛擬機器會將磁碟的第一個分割區用於根檔案系統。 |
| `deviceName` | `string` 選用。僅供輸出。指定一個由您自選的專屬裝置名稱，該名稱會反映在執行個體內 Linux 作業系統的 `/dev/disk/by-id/google-*` 樹狀結構中。這個名稱可用於從執行個體內部參照該裝置，以進行掛接、調整大小等操作。如果未指定，伺服器會為此磁碟選擇預設裝置名稱，格式為 persistent-disk-x，其中 x 是 Google Compute Engine 指派的數字。此欄位僅適用於永久磁碟。 |
| `guestOsFeatures[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeGuestOsFeature`)`` 僅供輸出。表示要在客體作業系統上啟用的功能清單。僅適用於可開機映像檔。請參閱「啟用客體作業系統功能」，查看可用選項清單。 |
| `index` | `integer` 僅供輸出。此磁碟的零起始索引，其中 0 保留給開機磁碟。如果執行個體連接了多個磁碟，每個磁碟都會有一個專屬索引編號。 |
| `initializeParams` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#LocalDiskInitializeParams`)`` 僅供輸入。指定將與新執行個體一同建立的新磁碟參數。使用初始化參數建立開機磁碟或連接至新執行個體的本機 SSD。此屬性與 source 屬性互斥；兩者只能擇一定義，不能同時定義。 |
| `interface` | `string` 指定連接此磁碟要使用的磁碟介面，可以是 SCSI 或 NVME。預設為 SCSI。永久磁碟一律必須使用 SCSI，如果嘗試以 SCSI 以外的格式連接永久磁碟，請求將會失敗。本機 SSD 可以使用 NVME 或 SCSI。如需瞭解 SCSI 相對於 NVMe 的效能特性，請參閱「本機 SSD 效能」。有效值： - `NVME` - `SCSI` |
| `kind` | `string` 僅供輸出。資源類型。對於連接的磁碟，一律為 compute#attachedDisk。 |
| `licenses[]` | `string` 僅供輸出。任何有效的公開可見授權。 |
| `mode` | `string` 連接此磁碟的模式，可以是 `READ_WRITE` 或 `READ_ONLY`。如果未指定，預設會以 `READ_WRITE` 模式連接磁碟。有效值： - `READ_ONLY` - `READ_WRITE` |
| `source` | `string` 指定現有永久磁碟資源的有效部分或完整網址。 |
| `type` | `string` 指定磁碟類型，可以是 `SCRATCH` 或 `PERSISTENT`。如果未指定，預設為 `PERSISTENT`。有效值： - `PERSISTENT` - `SCRATCH` |

## RuntimeGuestOsFeature

選用。要在客體作業系統上啟用的功能清單。僅適用於可開機映像檔。請參閱[啟用客體作業系統功能](https://cloud.google.com/compute/docs/images/create-delete-deprecate-private-images#guest-os-features)，查看可用選項清單。開機磁碟的客體作業系統功能。

| JSON representation |
|---|
| ``` { "type": string } ``` |

| Fields ||
|---|---|
| `type` | `string` 支援功能的 ID。請參閱[啟用客體作業系統功能](https://cloud.google.com/compute/docs/images/create-delete-deprecate-private-images#guest-os-features)，查看可用選項清單。有效值： - `FEATURE_TYPE_UNSPECIFIED` - `MULTI_IP_SUBNET` - `SECURE_BOOT` - `UEFI_COMPATIBLE` - `VIRTIO_SCSI_MULTIQUEUE` - `WINDOWS` |

## LocalDiskInitializeParams

僅供輸入。指定將與新執行個體一同建立的新磁碟參數。使用初始化參數建立開機磁碟或連接至新 Runtime 的本機 SSD。此屬性與 source 屬性互斥；兩者只能擇一定義，不能同時定義。

| JSON representation |
|---|
| ``` { "description": string, "diskName": string, "diskSizeGb": string, "diskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#DiskType`), "labels": { string: string, ... } } ``` |

| Fields ||
|---|---|
| `description` | `string` 選用。建立磁碟時請提供此屬性。 |
| `diskName` | `string` 選用。指定磁碟名稱。如果未指定，預設會使用執行個體的名稱。如果指定區域中已存在與執行個體同名的磁碟，系統會自動產生新名稱。 |
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 選用。以二進位 GB 為單位指定磁碟大小。如果未指定，磁碟大小將與映像檔相同（通常為 10GB）。如果有指定，大小必須等於或大於 10GB。預設為 100 GB。 |
| `diskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#DiskType`)`` 僅供輸入。連接至此執行個體的開機磁碟類型，預設為標準永久磁碟（`PD_STANDARD`）。 |
| `labels` | `map (key: string, value: string)` 選用。要套用至此磁碟的標籤。這些標籤日後可透過 disks.setLabels 方法修改。此欄位僅適用於永久磁碟。 一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

## DiskType

可能的磁碟類型。

| Enums ||
|---|---|
| `DISK_TYPE_UNSPECIFIED` | 未設定磁碟類型。 |
| `PD_STANDARD` | 標準永久磁碟類型。 |
| `PD_SSD` | SSD 永久磁碟類型。 |
| `PD_BALANCED` | 平衡永久磁碟類型。 |
| `PD_EXTREME` | 極致永久磁碟類型。 |

## EncryptionConfig

代表可套用至資源的自訂加密金鑰設定。這會加密虛擬機器中的所有磁碟。

| JSON representation |
|---|
| ``` { "kmsKey": string } ``` |

| Fields ||
|---|---|
| `kmsKey` | `string` 用來保護資源（例如磁碟）的客戶管理加密金鑰之 Cloud KMS 資源識別碼。格式如下： `projects/{PROJECT_ID}/locations/{REGION}/keyRings/{KEY_RING_NAME}/cryptoKeys/{KEY_NAME}` |

## RuntimeShieldedInstanceConfig

一組 Shielded Instance 選項。請參閱[使用支援的 Shielded VM 功能的映像檔](https://cloud.google.com/compute/docs/instances/modifying-shielded-vm)。並非所有組合都有效。

| JSON representation |
|---|
| ``` { "enableSecureBoot": boolean, "enableVtpm": boolean, "enableIntegrityMonitoring": boolean } ``` |

| Fields ||
|---|---|
| `enableSecureBoot` | `boolean` 定義執行個體是否已啟用 Secure Boot。Secure Boot 會驗證所有開機元件的數位簽章，並在簽章驗證失敗時停止開機程序，以協助確保系統僅執行正版軟體。依預設為停用。 |
| `enableVtpm` | `boolean` 定義執行個體是否已啟用 vTPM。依預設為啟用。 |
| `enableIntegrityMonitoring` | `boolean` 定義執行個體是否已啟用完整性監控。啟用後可監控並證明執行個體的開機完整性。證明是根據完整性政策基準執行。此基準最初是在建立執行個體時，從隱含信任的開機映像檔衍生而來。依預設為啟用。 |

## RuntimeAcceleratorConfig

可使用的硬體加速器類型定義。請參閱 [Compute Engine AcceleratorTypes](https://cloud.google.com/compute/docs/reference/beta/acceleratorTypes)。範例：

- `nvidia-tesla-k80`
- `nvidia-tesla-p100`
- `nvidia-tesla-v100`
- `nvidia-tesla-p4`
- `nvidia-tesla-t4`
- `nvidia-tesla-a100`

| JSON representation |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#AcceleratorType`), "coreCount": string } ``` |

| Fields ||
|---|---|
| `type` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#AcceleratorType`)`` 加速器型號。 |
| `coreCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 此加速器的核心數量。 |

## AcceleratorType

此加速器的類型。

| Enums ||
|---|---|
| `ACCELERATOR_TYPE_UNSPECIFIED` | 未指定加速器類型。 |
| `NVIDIA_TESLA_K80` | 加速器類型為 Nvidia Tesla K80。> [!WARNING] > 此項目已棄用！ |
| `NVIDIA_TESLA_P100` | 加速器類型為 Nvidia Tesla P100。 |
| `NVIDIA_TESLA_V100` | 加速器類型為 Nvidia Tesla V100。 |
| `NVIDIA_TESLA_P4` | 加速器類型為 Nvidia Tesla P4。 |
| `NVIDIA_TESLA_T4` | 加速器類型為 Nvidia Tesla T4。 |
| `NVIDIA_TESLA_A100` | 加速器類型為 Nvidia Tesla A100 - 40GB。 |
| `NVIDIA_L4` | 加速器類型為 Nvidia L4。 |
| `TPU_V2` | （即將推出）加速器類型為 TPU V2。 |
| `TPU_V3` | （即將推出）加速器類型為 TPU V3。 |
| `NVIDIA_TESLA_T4_VWS` | 加速器類型為 NVIDIA Tesla T4 Virtual Workstations。 |
| `NVIDIA_TESLA_P100_VWS` | 加速器類型為 NVIDIA Tesla P100 Virtual Workstations。 |
| `NVIDIA_TESLA_P4_VWS` | 加速器類型為 NVIDIA Tesla P4 Virtual Workstations。 |

## NicType

vNIC 驅動程式的類型。預設應為 UNSPECIFIED_NIC_TYPE。

| Enums ||
|---|---|
| `UNSPECIFIED_NIC_TYPE` | 未指定類型。 |
| `VIRTIO_NET` | VIRTIO |
| `GVNIC` | GVNIC |

## BootImage

此類型沒有欄位。
Runtime 所用開機映像檔的定義。用於協助 Runtime 升級。

## State

此 Runtime 的狀態定義。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定狀態。 |
| `STARTING` | 運算層正在啟動 Runtime。尚未就緒，無法使用。 |
| `PROVISIONING` | 運算層正在安裝必要的架構，並向筆記本 Proxy 註冊 Runtime。無法使用。 |
| `ACTIVE` | Runtime 目前正在執行。已就緒，可以使用。 |
| `STOPPING` | 控制邏輯正在停止 Runtime。無法使用。 |
| `STOPPED` | Runtime 已停止。無法使用。 |
| `DELETING` | Runtime 正在刪除。無法使用。 |
| `UPGRADING` | Runtime 正在升級。無法使用。 |
| `INITIALIZING` | Runtime 正在建立與設定。尚未就緒，無法使用。 |

## HealthState

Runtime 子狀態。

| Enums ||
|---|---|
| `HEALTH_STATE_UNSPECIFIED` | Runtime 子狀態不明。 |
| `HEALTHY` | 已知 Runtime 處於健康狀態（例如，重要常駐程式正在執行）。適用於 ACTIVE 狀態。 |
| `UNHEALTHY` | 已知 Runtime 處於不健康狀態（例如，重要常駐程式未執行）。適用於 ACTIVE 狀態。 |
| `AGENT_NOT_INSTALLED` | Runtime 尚未安裝健康狀態監控代理程式。適用於 ACTIVE 狀態。 |
| `AGENT_NOT_RUNNING` | Runtime 健康狀態監控代理程式未執行。適用於 ACTIVE 狀態。 |

## RuntimeAccessConfig

指定 Runtime 的登入設定

| JSON representation |
|---|
| ``` { "accessType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeAccessType`), "runtimeOwner": string, "proxyUri": string } ``` |

| Fields ||
|---|---|
| `accessType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#RuntimeAccessType`)`` 此執行個體的存取模式類型。 |
| `runtimeOwner` | `string` 建立後此 Runtime 的擁有者。格式： `alias@example.com` 目前僅支援一位擁有者。 |
| `proxyUri` | `string` 僅供輸出。用來存取 Runtime 的 Proxy 端點。 |

## RuntimeAccessType

存取 Runtime 的可能方式。驗證模式。目前僅支援：Single User。

| Enums ||
|---|---|
| `RUNTIME_ACCESS_TYPE_UNSPECIFIED` | 未指定的存取方式。 |
| `SINGLE_USER` | 單一使用者登入。 |
| `SERVICE_ACCOUNT` | Service Account 模式。在 Service Account 模式中，Runtime 建立者會指定一個存在於消費者專案中的 SA。使用 Runtime Service Account 欄位。存取 Runtime 的使用者需要 ActAs（Service Account User）權限。 |

## RuntimeSoftwareConfig

指定 Runtime 內部軟體的選擇與設定。要在 Runtime 上設定的屬性。屬性鍵以 `key:value` 格式指定，例如：

- `idleShutdown: true`
- `idleShutdownTimeout: 180`
- `enableHealthMonitoring: true`

| JSON representation |
|---|
| ``` { "notebookUpgradeSchedule": string, "idleShutdownTimeout": integer, "installGpuDriver": boolean, "customGpuDriverPath": string, "postStartupScript": string, "kernels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ContainerImage`) } ], "postStartupScriptBehavior": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#PostStartupScriptBehavior`), "enableHealthMonitoring": boolean, "idleShutdown": boolean, "upgradeable": boolean, "disableTerminal": boolean, "version": string, "mixerDisabled": boolean } ``` |

| Fields ||
|---|---|
| `notebookUpgradeSchedule` | `string` UTC 時區的 Cron 運算式，用於排程執行個體自動升級。請遵循 [cron 格式](https://en.wikipedia.org/wiki/Cron)。 |
| `idleShutdownTimeout` | `integer` 關閉 Runtime 前要等待的時間（分鐘）。預設值：180 分鐘 |
| `installGpuDriver` | `boolean` 自動安裝 Nvidia 驅動程式。預設值：True |
| `customGpuDriverPath` | `string` 指定存放 GPU 驅動程式的自訂 Cloud Storage 路徑。如果未指定，我們會自動從官方 GPU 驅動程式中選擇。 |
| `postStartupScript` | `string` 在筆記本執行個體完全開機後自動執行的 Bash 指令碼路徑。路徑必須是網址或 Cloud Storage 路徑（`gs://path-to-file/file-name`）。 |
| `kernels[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ContainerImage`)`` 選用。使用容器映像檔清單，做為筆記本執行個體中的核心。 |
| `postStartupScriptBehavior` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#PostStartupScriptBehavior`)`` 啟動後指令碼的行為。 |
| `enableHealthMonitoring` | `boolean` 驗證核心內部服務是否正在執行。預設值：True |
| `idleShutdown` | `boolean` Runtime 會在 idle_shutdown_time 過後自動關機。預設值：True |
| `upgradeable` | `boolean` 僅供輸出。布林值，表示映像檔系列中是否有較新的映像檔可用。 |
| `disableTerminal` | `boolean` 布林值，表示 JupyterLab 終端機是否可用。預設值：False |
| `version` | `string` 僅供輸出。開機映像檔的版本，例如 M100，取自映像檔的版本標籤。 |
| `mixerDisabled` | `boolean` 布林值，表示是否應停用 mixer 用戶端。預設值：False |

## PostStartupScriptBehavior

啟動後指令碼的行為。

| Enums ||
|---|---|
| `POST_STARTUP_SCRIPT_BEHAVIOR_UNSPECIFIED` | 未指定的啟動後指令碼行為。僅會在建立時執行一次。 |
| `RUN_EVERY_START` | 在每次啟動時執行建立期間提供的啟動後指令碼。 |
| `DOWNLOAD_AND_RUN_EVERY_START` | 在每次啟動時下載並執行提供的啟動後指令碼。 |

## RuntimeMetrics

包含 Runtime 常駐程式指標，例如作業系統、核心與工作階段統計資料。

| JSON representation |
|---|
| ``` { "systemMetrics": { string: string, ... } } ``` |

| Fields ||
|---|---|
| `systemMetrics` | `map (key: string, value: string)` 僅供輸出。系統指標。 一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

## RuntimeMigrationEligibility

RuntimeMigrationEligibility 代表從 GmN 遷移至 WbI 的可行性資訊。

| JSON representation |
|---|
| ``` { "warnings": [ enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Warning`) ], "errors": [ enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Error`) ] } ``` |

| Fields ||
|---|---|
| `warnings[]` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Warning`)`` 僅供輸出。某些設定會在遷移期間套用預設值。 |
| `errors[]` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Error`)`` 僅供輸出。某些設定會使 GmN 不符合自動遷移資格。需要手動遷移。 |

## Warning

遷移警告訊息表示某些設定會在遷移期間套用預設值。

| Enums ||
|---|---|
| `WARNING_UNSPECIFIED` | 預設類型。 |
| `UNSUPPORTED_ACCELERATOR_TYPE` | GmN 使用 WbI 不支援的加速器類型。遷移時將不含加速器。使用者可以在遷移後連接加速器。 |
| `UNSUPPORTED_OS` | GmN 使用 WbI 不支援的作業系統（例如 Debian 10）。在 WbI 中將以 Debian 11 取代。 |
| `RESERVED_IP_RANGE` | 此 GmN 設定了保留 IP 範圍，在 WbI 中已不再適用。 |
| `GOOGLE_MANAGED_NETWORK` | 此 GmN 設定了 Google 代管網路。請為遷移提供 `network` 與 `subnet` 選項。 |
| `POST_STARTUP_SCRIPT` | 此 GmN 設定了啟動後指令碼。請視需要為遷移提供 `postStartupScriptOption`。 |
| `SINGLE_USER` | 此 GmN 設定了單一使用者模式。請視需要為遷移提供 `serviceAccount` 選項。 |

## Error

遷移錯誤訊息表示某些設定會使 GmN 不符合自動遷移資格。需要手動遷移。

| Enums ||
|---|---|
| `ERROR_UNSPECIFIED` | 預設類型。 |
| `CUSTOM_CONTAINER` | GmN 設定了自訂容器，無法遷移。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/create` | 在指定的專案與位置中建立新的 Runtime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/delete` | 刪除單一 Runtime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/get` | 取得單一 Runtime 的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/getIamPolicy` | 取得資源的存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/list` | 列出指定專案與位置中的 Runtime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/migrate` | 將現有的 Runtime 遷移至新的 Workbench Instance。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/patch` | 更新筆記本 Runtime 設定。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/reportEvent` | 回報並處理 Runtime 事件。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/reset` | 重設受管理筆記本 Runtime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/setIamPolicy` | 在指定資源上設定存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/start` | 啟動受管理筆記本 Runtime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/stop` | 停止受管理筆記本 Runtime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/switch` | 切換受管理筆記本 Runtime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |