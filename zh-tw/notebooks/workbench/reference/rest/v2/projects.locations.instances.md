---
title: "執行個體"
original_title: "Instance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances"
lastmod: "2026-10-05T21:30:54+00:00"
---

## 資源：Instance

筆記本執行個體的定義。

| JSON representation |
|---|
| ``` { "name": string, "proxyUri": string, "instanceOwners": [ string ], "creator": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#State`), "upgradeHistory": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#UpgradeHistoryEntry`) } ], "id": string, "healthState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#HealthState`), "healthInfo": { string: string, ... }, "createTime": string, "updateTime": string, "disableProxyAccess": boolean, "labels": { string: string, ... }, "thirdPartyProxyUrl": string, "satisfiesPzs": boolean, "satisfiesPzi": boolean, "enableThirdPartyIdentity": boolean, "enableManagedEuc": boolean, "enableDeletionProtection": boolean, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "gceSetup": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#GceSetup`) } // 互斥欄位結束。 } ``` |

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 識別碼。這個筆記本執行個體的名稱。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` |
| `proxyUri` | `string` 僅供輸出。 用來存取 Jupyter 筆記本的 Proxy 端點。 |
| `instanceOwners[]` | `string` 選用。 建立後這個執行個體的擁有者。格式：`alias@example.com` 目前僅支援一位擁有者。如未指定，您的 VM 執行個體服務帳戶的所有服務帳戶使用者都可以使用這個執行個體。 |
| `creator` | `string` 僅供輸出。 傳送原始 instances.create 請求的實體電子郵件地址。 |
| `state` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#State`)`` 僅供輸出。 這個執行個體的狀態。 |
| `upgradeHistory[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#UpgradeHistoryEntry`)`` 僅供輸出。 這個執行個體的升級記錄。 |
| `id` | `string` 僅供輸出。 資源的唯一 ID。 |
| `healthState` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#HealthState`)`` 僅供輸出。 執行個體的健康狀態。 |
| `healthInfo` | `map (key: string, value: string)` 僅供輸出。 有關執行個體健康狀態的其他資訊。範例：healthInfo": { "docker_proxy_agent_status": "1", "docker_status": "1", "jupyterlab_api_status": "-1", "jupyterlab_status": "-1", "updated": "2020-10-18 09:40:03.573409" } 包含 `"key": value` 配對清單的物件。例如：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 執行個體建立時間。 使用 RFC 3339，產生的輸出一定會以 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移量。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 執行個體更新時間。 使用 RFC 3339，產生的輸出一定會以 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移量。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `disableProxyAccess` | `boolean` 選用。 如果為 true，筆記本執行個體將不會向 Proxy 註冊。 |
| `labels` | `map (key: string, value: string)` 選用。 要套用至這個執行個體的標籤。這些標籤之後可透過 instances.patch 方法修改。包含 `"key": value` 配對清單的物件。例如：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `thirdPartyProxyUrl` | `string` 僅供輸出。 用來存取 Jupyter 筆記本的 workforce pools Proxy 端點。 |
| `satisfiesPzs` | `boolean` 僅供輸出。 保留供日後用於區域分隔 (Zone Separation)。 |
| `satisfiesPzi` | `boolean` 僅供輸出。 保留供日後用於區域隔離 (Zone Isolation)。 |
| `enableThirdPartyIdentity` | `boolean` 選用。 指定筆記本可透過第三方身分識別提供者存取的旗標。 |
| `enableManagedEuc` | `boolean` 選用。 用來為執行個體啟用受管終端使用者憑證的旗標。 |
| `enableDeletionProtection` | `boolean` 選用。 如果為 true，將為這個 Workbench 執行個體啟用刪除保護。如果為 false，將停用這個 Workbench 執行個體的刪除保護。 |
| 筆記本執行個體的設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： ||
| `gceSetup` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#GceSetup`)`` 選用。 筆記本的 Compute Engine 設定。使用筆記本定義的欄位。 |
| 互斥欄位結束。 ||

## GceSetup

在 Resources 與 Identity 之外設定 VM 執行個體方式的定義。

| JSON representation |
|---|
| ``` { "machineType": string, "minCpuPlatform": string, "acceleratorConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#AcceleratorConfig`) } ], "serviceAccounts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#ServiceAccount`) } ], "bootDisk": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#BootDisk`) }, "dataDisks": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DataDisk`) } ], "shieldedInstanceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#ShieldedInstanceConfig`) }, "networkInterfaces": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#NetworkInterface`) } ], "disablePublicIp": boolean, "tags": [ string ], "metadata": { string: string, ... }, "systemMetadata": { string: string, ... }, "enableIpForwarding": boolean, "gpuDriverConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#GPUDriverConfig`) }, "confidentialInstanceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#ConfidentialInstanceConfig`) }, "instanceId": string, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "vmImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#VmImage`) }, "containerImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#ContainerImage`) } // 互斥欄位結束。 } ``` |

| Fields ||
|---|---|
| `machineType` | `string` 選用。 VM 執行個體的機器類型。<https://cloud.google.com/compute/docs/machine-resource> |
| `minCpuPlatform` | `string` 選用。 這個執行個體要使用的最低 CPU 平台。有效值清單請見 <https://cloud.google.com/compute/docs/instances/specify-min-cpu-platform#availablezones> |
| `acceleratorConfigs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#AcceleratorConfig`)`` 選用。 這個執行個體使用的硬體加速器。如果您使用加速器，請確認您的設定具備[足夠的 vCPU 與記憶體，可支援您選取的 `machineType`](https://cloud.google.com/compute/docs/gpus/#gpus-list)。目前僅支援一個加速器設定。 |
| `serviceAccounts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#ServiceAccount`)`` 選用。 做為 VM 執行個體身分識別的服務帳戶。目前僅支援一個服務帳戶。 |
| `bootDisk` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#BootDisk`)`` 選用。 VM 的開機磁碟。 |
| `dataDisks[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DataDisk`)`` 選用。 附加至 VM 執行個體的資料磁碟。目前僅支援一個資料磁碟。 |
| `shieldedInstanceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#ShieldedInstanceConfig`)`` 選用。 Shielded VM 設定。[使用支援的 Shielded VM 功能的映像檔](https://cloud.google.com/compute/docs/instances/modifying-shielded-vm)。 |
| `networkInterfaces[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#NetworkInterface`)`` 選用。 VM 的網路介面。僅支援一個介面。 |
| `disablePublicIp` | `boolean` 選用。 如果為 true，不會為這個 VM 執行個體指派外部 IP。 |
| `tags[]` | `string` 選用。 要加入執行階段的 Compute Engine 網路標記（請參閱[新增網路標記](https://cloud.google.com/vpc/docs/add-remove-network-tags)）。 |
| `metadata` | `map (key: string, value: string)` 選用。 要套用至這個執行個體的自訂中繼資料。包含 `"key": value` 配對清單的物件。例如：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `systemMetadata` | `map (key: string, value: string)` 僅供輸出。 代表這個執行個體的系統管理中繼資料：`metadata` 中鍵為 Workbench 系統辨識的鍵的子集。包含 `"key": value` 配對清單的物件。例如：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `enableIpForwarding` | `boolean` 選用。 是否啟用 IP 轉送的旗標，預設為 false／關閉。<https://cloud.google.com/vpc/docs/using-routes#canipforward> |
| `gpuDriverConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#GPUDriverConfig`)`` 選用。 GPU 驅動程式設定。 |
| `confidentialInstanceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#ConfidentialInstanceConfig`)`` 選用。 機密執行個體設定。 |
| `instanceId` | `string` 僅供輸出。 Compute Engine 執行個體資源的唯一 ID。 |
| 映像檔類型：可以是 VM 映像檔或容器映像檔。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： ||
| `vmImage` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#VmImage`)`` 選用。 使用 Compute Engine VM 映像檔啟動筆記本執行個體。 |
| `containerImage` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#ContainerImage`)`` 選用。 使用容器映像檔啟動筆記本執行個體。 |
| 互斥欄位結束。 ||

## AcceleratorConfig

VM 執行個體的加速器設定。硬體加速器的定義。請注意，`type` 與 `coreCount` 的組合不會經過檢查。不支援 TPU。如需找出有效的組合，請參閱 [Compute Engine 上的 GPU](https://cloud.google.com/compute/docs/gpus/#gpus-list)。

| JSON representation |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#AcceleratorType`), "coreCount": string } ``` |

| Fields ||
|---|---|
| `type` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#AcceleratorType`)`` 選用。 這個加速器的類型。 |
| `coreCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選用。 這個加速器的核心數量。 |

## AcceleratorType

可在這個執行個體上使用的硬體加速器類型的定義。

| Enums ||
|---|---|
| `ACCELERATOR_TYPE_UNSPECIFIED` | 未指定加速器類型。 |
| `NVIDIA_TESLA_P100` | 已淘汰：請改用 `NVIDIA_TESLA_T4` (N1) 或 `NVIDIA_L4` (G2)。Compute Engine 正在全機群淘汰 NVIDIA Tesla P100 GPU，新執行個體已無法使用。> [!WARNING] > 這個項目已淘汰！ |
| `NVIDIA_TESLA_V100` | 加速器類型為 Nvidia Tesla V100。 |
| `NVIDIA_TESLA_P4` | 加速器類型為 Nvidia Tesla P4。 |
| `NVIDIA_TESLA_T4` | 加速器類型為 Nvidia Tesla T4。 |
| `NVIDIA_TESLA_A100` | 加速器類型為 Nvidia Tesla A100 - 40GB。 |
| `NVIDIA_A100_80GB` | 加速器類型為 Nvidia Tesla A100 - 80GB。 |
| `NVIDIA_L4` | 加速器類型為 Nvidia Tesla L4。 |
| `NVIDIA_H100_80GB` | 加速器類型為 Nvidia Tesla H100 - 80GB。 |
| `NVIDIA_H100_MEGA_80GB` | 加速器類型為 Nvidia Tesla H100 - MEGA 80GB。 |
| `NVIDIA_H200_141GB` | 加速器類型為 Nvidia Tesla H200 - 141GB。 |
| `NVIDIA_TESLA_T4_VWS` | 加速器類型為 NVIDIA Tesla T4 虛擬工作站。 |
| `NVIDIA_TESLA_P100_VWS` | 已淘汰：請改用 `NVIDIA_TESLA_T4_VWS`。Compute Engine 正在全機群淘汰 NVIDIA Tesla P100 GPU（虛擬工作站），新執行個體已無法使用。> [!WARNING] > 這個項目已淘汰！ |
| `NVIDIA_TESLA_P4_VWS` | 加速器類型為 NVIDIA Tesla P4 虛擬工作站。 |
| `NVIDIA_B200` | 加速器類型為 NVIDIA B200。 |
| `NVIDIA_RTX6000` | NVIDIA RTX 6000。 |

## ServiceAccount

做為身分識別的服務帳戶。

| JSON representation |
|---|
| ``` { "email": string, "scopes": [ string ] } ``` |

| Fields ||
|---|---|
| `email` | `string` 選用。 服務帳戶的電子郵件地址。 |
| `scopes[]` | `string` 僅供輸出。 要提供給這個服務帳戶的範圍清單。由 CLH 設定為 <https://www.googleapis.com/auth/cloud-platform> |

## VmImage

用於啟動筆記本執行個體的自訂 Compute Engine 虛擬機器映像檔的定義，環境直接安裝於 VM 上。

| JSON representation |
|---|
| ``` { "project": string, "imageDescription": string, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "name": string, "family": string // 互斥欄位結束。 } ``` |

| Fields ||
|---|---|
| `project` | `string` 必要。 這個 VM 映像檔所屬的 Google Cloud 專案名稱。格式：`{projectId}` |
| `imageDescription` | `string` 僅供輸出。 執行個體上執行的映像檔的人類可讀描述（例如 "Debian 11, Python 3.10"），於讀取時根據映像檔發布設定（來源依據）衍生。無法辨識的開機磁碟映像檔會設為 "Custom"。 |
| 外部 Compute Engine VM 映像檔的參照。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： ||
| `name` | `string` 選用。 使用 VM 映像檔名稱尋找映像檔。 |
| `family` | `string` 選用。 使用這個 VM 映像檔系列尋找映像檔；將使用此系列中最新的映像檔。 |
| 互斥欄位結束。 ||

## ContainerImage

用於啟動筆記本執行個體的容器映像檔的定義，環境安裝於容器中。

| JSON representation |
|---|
| ``` { "repository": string, "tag": string } ``` |

| Fields ||
|---|---|
| `repository` | `string` 必要。 容器映像檔存放庫的路徑。例如：`gcr.io/{projectId}/{imageName}` |
| `tag` | `string` 選用。 容器映像檔的標記。如未指定，預設為最新標記。 |

## BootDisk

開機磁碟的定義。

| JSON representation |
|---|
| ``` { "diskSizeGb": string, "diskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DiskType`), "diskEncryption": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DiskEncryption`), "kmsKey": string } ``` |

| Fields ||
|---|---|
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 選用。 附加至這個執行個體的開機磁碟大小（以 GB 為單位），上限為 64000 GB (64 TB)。如未指定，預設為建議值 150GB。 |
| `diskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DiskType`)`` 選用。 指出磁碟的類型。 |
| `diskEncryption` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DiskEncryption`)`` 選用。 開機磁碟與資料磁碟使用的磁碟加密方法，預設為 GMEK。 |
| `kmsKey` | `string` 選用。 用於加密磁碟的 KMS 金鑰，僅在 diskEncryption 為 CMEK 時適用。格式：`projects/{projectId}/locations/{location}/keyRings/{key_ring_id}/cryptoKeys/{key_id}` 進一步瞭解如何使用自己的加密金鑰。 |

## DiskType

可能的磁碟類型。

| Enums ||
|---|---|
| `DISK_TYPE_UNSPECIFIED` | 未設定磁碟類型。 |
| `PD_STANDARD` | 標準持續性磁碟類型。 |
| `PD_SSD` | SSD 持續性磁碟類型。 |
| `PD_BALANCED` | 平衡式持續性磁碟類型。 |
| `PD_EXTREME` | 極致持續性磁碟類型。 |
| `HYPERDISK_BALANCED` | 代表 Hyperdisk Balanced 持續性磁碟類型。可用做開機磁碟或資料磁碟。 |
| `HYPERDISK_EXTREME` | 代表 Hyperdisk Extreme 持續性磁碟類型。只能用做資料磁碟。 |
| `HYPERDISK_THROUGHPUT` | 代表 Hyperdisk Throughput 持續性磁碟類型。只能用做資料磁碟。 |
| `HYPERDISK_BALANCED_HIGH_AVAILABILITY` | 代表 Hyperdisk Balanced High Availability 持續性磁碟類型。可用做開機磁碟或資料磁碟。 |
| `HYPERDISK_ML` | 代表 Hyperdisk ML 持續性磁碟類型。可用做開機磁碟或資料磁碟。 |

## DiskEncryption

磁碟加密選項的定義。

| Enums ||
|---|---|
| `DISK_ENCRYPTION_UNSPECIFIED` | 未指定磁碟加密。 |
| `GMEK` | 使用 Google 管理的加密金鑰加密開機磁碟。 |
| `CMEK` | 使用客戶管理的加密金鑰加密開機磁碟。 |

## DataDisk

附加至執行個體的磁碟資源。

| JSON representation |
|---|
| ``` { "diskSizeGb": string, "diskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DiskType`), "diskEncryption": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DiskEncryption`), "kmsKey": string, "resourcePolicies": [ string ] } ``` |

| Fields ||
|---|---|
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 選用。 附加至這個 VM 執行個體的磁碟大小（以 GB 為單位），上限為 64000 GB (64 TB)。如未指定，預設為 100。 |
| `diskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DiskType`)`` 選用。 指出磁碟的類型。 |
| `diskEncryption` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DiskEncryption`)`` 選用。 開機磁碟與資料磁碟使用的磁碟加密方法，預設為 GMEK。 |
| `kmsKey` | `string` 選用。 用於加密磁碟的 KMS 金鑰，僅在 diskEncryption 為 CMEK 時適用。格式：`projects/{projectId}/locations/{location}/keyRings/{key_ring_id}/cryptoKeys/{key_id}` 進一步瞭解如何使用自己的加密金鑰。 |
| `resourcePolicies[]` | `string` 選用。 要套用至資料磁碟的資源政策。 |

## ShieldedInstanceConfig

一組 Shielded Instance 選項。請參閱[使用支援的 Shielded VM 功能的映像檔](https://cloud.google.com/compute/docs/instances/modifying-shielded-vm)。並非所有組合都有效。

| JSON representation |
|---|
| ``` { "enableSecureBoot": boolean, "enableVtpm": boolean, "enableIntegrityMonitoring": boolean } ``` |

| Fields ||
|---|---|
| `enableSecureBoot` | `boolean` 選用。 定義 VM 執行個體是否啟用安全開機 (Secure Boot)。安全開機會驗證所有開機元件的數位簽章，並在簽章驗證失敗時停止開機程序，以確保系統只執行正版軟體。預設為停用。 |
| `enableVtpm` | `boolean` 選用。 定義 VM 執行個體是否啟用 vTPM。 |
| `enableIntegrityMonitoring` | `boolean` 選用。 定義 VM 執行個體是否啟用完整性監控。啟用後可監控 VM 執行個體開機完整性並加以證明。證明作業會對照完整性政策基準執行。此基準最初是在建立 VM 執行個體時，根據隱含信任的開機映像檔衍生而來。 |

## NetworkInterface

附加至 VM 的網路介面資源的定義。

| JSON representation |
|---|
| ``` { "network": string, "subnet": string, "nicType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#NicType`), "accessConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#AccessConfig`) } ], "internalIp": string } ``` |

| Fields ||
|---|---|
| `network` | `string` 選用。 這個 VM 執行個體所在的 VPC 名稱。格式：`projects/{projectId}/global/networks/{network_id}` |
| `subnet` | `string` 選用。 這個 VM 執行個體所在的子網路名稱。格式：`projects/{projectId}/regions/{region}/subnetworks/{subnetwork_id}` |
| `nicType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#NicType`)`` 選用。 這個介面要使用的 vNIC 類型。可以是 gVNIC 或 VirtioNet。 |
| `accessConfigs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#AccessConfig`)`` 選用。 這個介面的設定陣列。目前僅支援一種存取設定 ONE_TO_ONE_NAT。如未指定 accessConfigs，執行個體將透過臨時外部 IP 位址存取外部網際網路。 |
| `internalIp` | `string` 選用。 與這個執行個體相關聯的內部 IP 位址。指定這個執行個體所在子網路可用的未使用靜態內部 IP 位址，或將這個欄位留空，以使用子網路臨時範圍內的 IP。 |

## NicType

vNIC 驅動程式的類型。預設值應為 NIC_TYPE_UNSPECIFIED。

| Enums ||
|---|---|
| `NIC_TYPE_UNSPECIFIED` | 未指定類型。 |
| `VIRTIO_NET` | VIRTIO |
| `GVNIC` | GVNIC |

## AccessConfig

附加至執行個體網路介面的存取設定。

| JSON representation |
|---|
| ``` { "externalIp": string } ``` |

| Fields ||
|---|---|
| `externalIp` | `string` 選用。 與這個執行個體相關聯的外部 IP 位址。指定專案可用的未使用靜態外部 IP 位址，或將這個欄位留空，以使用共用臨時 IP 位址集區中的 IP。如果您指定靜態外部 IP 位址，該位址必須位於與執行個體所在區域相同的地區。 |

## GPUDriverConfig

GPU 驅動程式設定

| JSON representation |
|---|
| ``` { "enableGpuDriver": boolean, "customGpuDriverPath": string } ``` |

| Fields ||
|---|---|
| `enableGpuDriver` | `boolean` 選用。 終端使用者是否授權 Google Cloud 在這個 VM 執行個體上安裝 GPU 驅動程式。如果這個欄位為空或設為 false，將不會安裝 GPU 驅動程式。僅適用於具備 GPU 的執行個體。 |
| `customGpuDriverPath` | `string` 選用。 指定存放 GPU 驅動程式的自訂 Cloud Storage 路徑。如未指定，我們會自動從官方 GPU 驅動程式中選擇。 |

## ConfidentialInstanceConfig

一組機密執行個體選項。

| JSON representation |
|---|
| ``` { "confidentialInstanceType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#ConfidentialInstanceType`) } ``` |

| Fields ||
|---|---|
| `confidentialInstanceType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#ConfidentialInstanceType`)`` 選用。 定義機密執行個體使用的技術類型。 |

## ConfidentialInstanceType

機密執行個體的類型。

| Enums ||
|---|---|
| `CONFIDENTIAL_INSTANCE_TYPE_UNSPECIFIED` | 未指定類型。請勿使用這個值。 |
| `SEV` | AMD 安全加密虛擬化 (Secure Encrypted Virtualization)。 |

## State

這個執行個體狀態的定義。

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
| `SUSPENDING` | 執行個體正在暫停。 |
| `SUSPENDED` | 執行個體已暫停。 |
| `ORPHANED` | 執行個體沒有 VM。升級移除了原始 VM，但無法建立替代 VM；資料磁碟與所有快照均完好無損。請重試升級以完成作業，或將執行個體回復至升級開始前拍攝的快照。 |

## UpgradeHistoryEntry

VM 映像檔升級記錄的項目。

| JSON representation |
|---|
| ``` { "snapshot": string, "vmImage": string, "containerImage": string, "framework": string, "version": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#State_1`), "createTime": string, "action": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#Action`), "targetVersion": string } ``` |

| Fields ||
|---|---|
| `snapshot` | `string` 選用。 升級前這個筆記本執行個體開機磁碟的快照。 |
| `vmImage` | `string` 選用。 這次執行個體升級前的 VM 映像檔。 |
| `containerImage` | `string` 選用。 這次執行個體升級前的容器映像檔。 |
| `framework` | `string` 選用。 這個筆記本執行個體的架構。 |
| `version` | `string` 選用。 這次升級前筆記本執行個體的版本。 |
| `state` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#State_1`)`` 僅供輸出。 這個執行個體升級記錄項目的狀態。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 不可變更。 建立這個執行個體升級記錄項目的時間。 使用 RFC 3339，產生的輸出一定會以 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移量。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `action` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#Action`)`` 選用。 動作。Rolloback 或 Upgrade。 |
| `targetVersion` | `string` 選用。 目標 VM 版本，例如 m63。 |

## State

這個升級記錄項目狀態的定義。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定狀態。 |
| `STARTED` | 執行個體升級已開始。 |
| `SUCCEEDED` | 執行個體升級已成功。 |
| `FAILED` | 執行個體升級已失敗。 |

## Action

這個升級記錄項目操作的定義。

| Enums ||
|---|---|
| `ACTION_UNSPECIFIED` | 未指定操作。 |
| `UPGRADE` | 升級。 |
| `ROLLBACK` | 回復。 |

## HealthState

執行個體的健康狀態。

| Enums ||
|---|---|
| `HEALTH_STATE_UNSPECIFIED` | 執行個體的子狀態不明。 |
| `HEALTHY` | 已知執行個體處於健康狀態（例如關鍵常駐程式正在執行）。適用於 ACTIVE 狀態。 |
| `UNHEALTHY` | 已知執行個體處於不健康狀態（例如關鍵常駐程式未在執行）。適用於 ACTIVE 狀態。 |
| `AGENT_NOT_INSTALLED` | 執行個體尚未安裝健康狀態監控代理程式。適用於 ACTIVE 狀態。 |
| `AGENT_NOT_RUNNING` | 執行個體健康狀態監控代理程式未在執行。適用於 ACTIVE 狀態。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/checkUpgradability` | 檢查筆記本執行個體是否可升級。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/create` | 在指定專案與位置中建立新的執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/delete` | 刪除單一執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/diagnose` | 根據執行個體建立診斷檔案並執行診斷工具。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/get` | 取得單一執行個體的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getConfig` | 傳回各種設定參數。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getIamPolicy` | 取得資源的存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/list` | 列出指定專案與位置中的執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch` | UpdateInstance 會更新執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/reset` | 重設筆記本執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/resizeDisk` | 將筆記本執行個體的磁碟擴充至更高容量。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/restore` | RestoreInstance 會從 BackupSource 還原執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/rollback` | 將筆記本執行個體回復至先前版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/setIamPolicy` | 在指定資源上設定存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/start` | 啟動筆記本執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/stop` | 停止筆記本執行個體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/upgrade` | 將筆記本執行個體升級至最新版本。 |