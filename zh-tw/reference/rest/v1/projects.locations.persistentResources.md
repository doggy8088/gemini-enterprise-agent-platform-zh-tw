---
title: "REST 資源：projects.locations.persistentResources"
original_title: "REST Resource: projects.locations.persistentResources"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources"
lastmod: "2026-06-09T17:57:34+00:00"
---

# REST 資源：projects.locations.persistentResources

## 資源：PersistentResource

代表專供使用者執行自訂工作負載的長期資源。PersistentResource 可以有多個節點集區，每個節點集區可以有自己的機器規格。
欄位 `name` `string` 不可變更。PersistentResource 的資源名稱。
`displayName` `string` 選填。PersistentResource 的顯示名稱。名稱長度最多可達 128 個字元，可由任何 UTF-8 字元組成。
`resourcePools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#ResourcePool`)`` 必填。不同資源集區的規格。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#State`)`` 僅供輸出。Study 的詳細狀態。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。只有在 persistent resource 的狀態為 `STOPPING` 或 `ERROR` 時才會填入。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。PersistentResource 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。PersistentResource 首次進入 `RUNNING` 狀態的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。PersistentResource 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`labels` `map (key: string, value: string)` 選填。用於整理 PersistentResource 的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

如需標籤的更多資訊與範例，請參閱 <https://goo.gl/xmQnxf>。
`network` `string` 選填。與 Agent Platform 對接以代管 persistent resources 的 Compute Engine [網路](https://docs.cloud.google.com/compute/docs/networks-and-firewalls#networks)完整名稱。例如，`projects/12345/global/networks/myVPC`。[格式](https://docs.cloud.google.com/compute/docs/reference/rest/v1/networks/insert)為 `projects/{project}/global/networks/{network}` 的形式。其中 {project} 是專案編號，例如 `12345`，{network} 是網路名稱。

若要指定此欄位，您必須已[為 Agent Platform 設定 VPC 網路對接](https://cloud.google.com/vertex-ai/docs/general/vpc-peering)。

若未指定此欄位，資源不會與任何網路對接。
`pscInterfaceConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PscInterfaceConfig`)`` 選填。PersistentResource 的 PSC-I 設定。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` 選填。PersistentResource 的客戶自管加密金鑰規格。若已設定，此 PersistentResource 及其所有子資源都會以此金鑰保護。
`resourceRuntimeSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#ResourceRuntimeSpec`)`` 選填。Persistent Resource 執行階段規格。例如，用於 Ray 叢集設定。
`resourceRuntime` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#ResourceRuntime`)`` 僅供輸出。Persistent Resource 的執行階段資訊。
`reservedIpRanges[]` `string` 選填。可供此 persistent resource 使用的 VPC 網路下保留 IP 範圍名稱清單。

若已設定，我們會在提供的 IP 範圍內部署 persistent resource。否則，persistent resource 會部署到所提供 VPC 網路下的任何 IP 範圍。

範例：\['vertex-ai-ip-range'\]。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "resourcePools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#ResourcePool`) } ], "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#State`), "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "createTime": string, "startTime": string, "updateTime": string, "labels": { string: string, ... }, "network": string, "pscInterfaceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PscInterfaceConfig`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, "resourceRuntimeSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#ResourceRuntimeSpec`) }, "resourceRuntime": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#ResourceRuntime`) }, "reservedIpRanges": [ string ], "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## ResourcePool

代表 PersistentResource 中一組同類型資源（例如機器類型、磁碟與加速器）的規格。
欄位 `id` `string` 不可變更。PersistentResource 中用於參照此資源集區的唯一 ID。使用者可視需要自行指定，否則會自動產生。
`machineSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec`)`` 必填。不可變更。單一機器的規格。
`diskSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#DiskSpec`)`` 選填。此節點集區中機器的磁碟規格。
`usedReplicaCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此資源集區目前由訓練作業使用的機器數量。將取代 idle_replica_count。
`autoscalingSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#AutoscalingSpec`)`` 選填。用於設定 GKE 或 Ray-on-Vertex 自動擴縮的選填規格。
`replicaCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。此資源集區要使用的機器總數。

| JSON 表示法 |
|---|
| ``` { "id": string, "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec`) }, "diskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#DiskSpec`) }, "usedReplicaCount": string, "autoscalingSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#AutoscalingSpec`) }, "replicaCount": string } ``` |

## AutoscalingSpec

啟用自動擴縮時允許的副本數量下限／上限
欄位 `minReplicaCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。節點集區中的副本數量下限，必須 ≤ replicaCount 且 \< maxReplicaCount，否則會擲出錯誤。對於啟用自動擴縮的 Ray-on-Vertex，我們允許 resource_pool 的 minReplicaCount 為 0，以符合 OSS Ray 的行為（<https://docs.ray.io/en/latest/cluster/vms/user-guides/configuring-autoscaling.html#cluster-config-parameters>）。至於 Persistent Resource，minReplicaCount 必須 \> 0，我們已在 CreatePersistentResourceRequestValidator.java 中加入對應的驗證。
`maxReplicaCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。節點集區中的副本數量上限，必須 ≥ replicaCount 且 \> minReplicaCount，否則會擲出錯誤

| JSON 表示法 |
|---|
| ``` { "minReplicaCount": string, "maxReplicaCount": string } ``` |

## State

描述 PersistentResource 的狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 未設定。 |
| `PROVISIONING` | PROVISIONING 狀態表示 persistent resources 正在建立。 |
| `RUNNING` | RUNNING 狀態表示 persistent resource 狀況良好且可完全使用。 |
| `STOPPING` | STOPPING 狀態表示 persistent resource 正在刪除。 |
| `ERROR` | ERROR 狀態表示 persistent resource 可能無法使用。詳細資訊請參閱 `error` 欄位。 |
| `REBOOTING` | REBOOTING 狀態表示 persistent resource 正在重新啟動（PR 目前無法使用，但預期稍後會再次就緒）。 |
| `UPDATING` | UPDATING 狀態表示 persistent resource 正在更新。 |

## ResourceRuntimeSpec

PersistentResource 執行個體上執行階段的設定，包括但不限於：

- 用於執行工作負載的服務帳戶。
- 是否將其設為專用的 Ray 叢集。
欄位 `serviceAccountSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#ServiceAccountSpec`)`` 選填。設定在 PersistentResource 上使用工作負載身分。
`raySpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#RaySpec`)`` 選填。Ray 叢集設定。在 PersistentResource 上建立專用 RayCluster 時必填。

| JSON 表示法 |
|---|
| ``` { "serviceAccountSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#ServiceAccountSpec`) }, "raySpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#RaySpec`) } } ``` |

## ServiceAccountSpec

使用自訂服務帳戶執行工作負載的設定。
欄位 `enableCustomServiceAccount` `boolean` 必填。若為 true，執行資源上的任何工作負載（例如 Vertex Jobs）時會強制使用自訂的使用者自管服務帳戶。否則，會使用 [Agent Platform 自訂程式碼服務代理](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents)。
`serviceAccount` `string` 選填。在符合下列所有條件時必填 \* `enableCustomServiceAccount` 為 true；\* 任何執行階段已在建立時透過 `ResourceRuntimeSpec` 指定，例如 Ray

使用者必須對此服務帳戶具備 `iam.serviceAccounts.actAs` 權限，指定的執行階段容器才會以該服務帳戶的身分執行。

若要在建立後使用自訂服務帳戶向此 PersistentResource 提交作業，請勿設定此欄位，僅在作業內指定 `serviceAccount`。

| JSON 表示法 |
|---|
| ``` { "enableCustomServiceAccount": boolean, "serviceAccount": string } ``` |

## RaySpec

Ray 叢集的設定資訊。實驗性推出時，Ray 叢集建立與 Persistent 叢集建立為 1:1 對應：我們會將 Persistent 叢集內的所有節點佈建為 Ray 節點。
欄位 `imageUri` `string` 選填。使用者可從 [Vertex 預先建置的映像檔](https://cloud.google.com/vertex-ai/docs/training/pre-built-containers)中選擇慣用的 ML 框架（例如 TensorFlow 或 Pytorch）所用的預設映像檔。此欄位或 resourcePoolImages 其中之一為必填。若需要所有資源集區使用相同的 Ray 映像檔，請使用此欄位。否則，請使用 {@code resourcePoolImages} 欄位。
`resourcePoolImages` `map (key: string, value: string)` 選填。若未設定 imageUri，則為必填。resource_pool_id 對應預先建置 Ray 映像檔的對應表，適用於使用者需要為不同的 head/worker 集區使用不同映像檔的情況。此對應表必須涵蓋所有資源集區 ID。範例：{ "ray_head_node_pool": "head image" "ray_worker_node_pool1": "worker image" "ray_worker_node_pool2": "another worker image" }
`headNodeResourcePoolId` `string` 選填。用於指出哪個資源集區將作為 Ray head 節點（該集區內的第一個節點）。若未設定此欄位，預設會使用第一個 workerpool 中的機器作為 head 節點。
`rayMetricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#RayMetricSpec`)`` 選填。Ray 指標設定。
`rayLogsSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#RayLogsSpec`)`` 選填。OSS Ray 記錄設定。

| JSON 表示法 |
|---|
| ``` { "imageUri": string, "resourcePoolImages": { string: string, ... }, "headNodeResourcePoolId": string, "rayMetricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#RayMetricSpec`) }, "rayLogsSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#RayLogsSpec`) } } ``` |

## RayMetricSpec

Ray 指標的設定。
欄位 `disabled` `boolean` 選填。用於停用 Ray 指標收集的旗標。

| JSON 表示法 |
|---|
| ``` { "disabled": boolean } ``` |

## RayLogsSpec

Ray OSS 記錄的設定。
欄位 `disabled` `boolean` 選填。用於停用將 Ray OSS 記錄匯出至 Cloud Logging 的旗標。

| JSON 表示法 |
|---|
| ``` { "disabled": boolean } ``` |

## ResourceRuntime

以輸出形式呈現的 Persistent Cluster 執行階段資訊
欄位 `accessUris` `map (key: string, value: string)` 僅供輸出。供使用者連線至叢集的 URI。範例：{ "RAY_HEAD_NODE_INTERNAL_IP": "head-node-IP:10001" "RAY_DASHBOARD_URI": "ray-dashboard-address:8888" }

| JSON 表示法 |
|---|
| ``` { "accessUris": { string: string, ... } } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources/create` | 建立 PersistentResource。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources/delete` | 刪除 PersistentResource。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources/get` | 取得 PersistentResource。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources/list` | 列出某個位置中的 PersistentResource。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources/patch` | 更新 PersistentResource。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources/reboot` | 重新啟動 PersistentResource。 |
