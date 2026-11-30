---
title: "REST 資源：projects.locations.indexEndpoints"
original_title: "REST Resource: projects.locations.indexEndpoints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints"
lastmod: "2026-06-09T17:56:54+00:00"
---

# REST 資源：projects.locations.indexEndpoints

## 資源：IndexEndpoint

索引會部署到其中。一個 IndexEndpoint 可以有多個 DeployedIndexes。
欄位 `name` `string` 僅供輸出。IndexEndpoint 的資源名稱。
`displayName` `string` 必填。IndexEndpoint 的顯示名稱。名稱最多可為 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` IndexEndpoint 的說明。
`deployedIndexes[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#DeployedIndex`)`` 僅供輸出。部署在此端點中的索引。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。若未設定，將執行盲目的 "overwrite" 更新。
`labels` `map (key: string, value: string)` 用於組織 IndexEndpoints 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 IndexEndpoint 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 IndexEndpoint 最近一次更新的時間戳記。當端點的 DeployedIndexes 更新時（例如由於其所部署的原始 Indexes 更新），此時間戳記不會更新。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`network` `string` 選填。IndexEndpoint 應對接的 Google Compute Engine [網路](https://cloud.google.com/compute/docs/networks-and-firewalls#networks) 完整名稱。

必須已為該網路設定私人服務存取。若未指定，端點不會與任何網路對接。

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint.FIELDS.network` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint.FIELDS.private_service_connect_config` 互斥。

[格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert)：`projects/{project}/global/networks/{network}`。其中 {project} 是專案編號，例如 '12345'，{network} 是網路名稱。
`enablePrivateServiceConnect
(deprecated)` `boolean`

> [!WARNING]
> This item is deprecated!

選填。已淘汰：如果為 true，透過私人服務連線公開 IndexEndpoint。

下列欄位中只能設定其中一個：`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint.FIELDS.network` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint.FIELDS.enable_private_service_connect`。
`privateServiceConnectConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`)`` 選填。私人服務連線的設定。

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint.FIELDS.network` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint.FIELDS.private_service_connect_config` 互斥。
`publicEndpointEnabled` `boolean` 選填。如果為 true，已部署的索引可透過公開端點存取。
`publicEndpointDomainName` `string` 僅供輸出。如果 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint.FIELDS.public_endpoint_enabled` 為 true，此欄位將填入此索引端點要使用的網域名稱。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 不可變更。IndexEndpoint 的客戶自管加密金鑰規格。若設定此項目，此 IndexEndpoint 及其所有子資源都將由此金鑰保護。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "deployedIndexes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#DeployedIndex`) } ], "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "network": string, "enablePrivateServiceConnect": boolean, "privateServiceConnectConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`) }, "publicEndpointEnabled": boolean, "publicEndpointDomainName": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## DeployedIndex

Index 的部署。IndexEndpoints 包含一或多個 DeployedIndexes。
欄位 `id` `string` 必填。DeployedIndex 的使用者指定 ID。ID 最多可為 128 個字元，必須以字母開頭，且只能包含字母、數字與底線。ID 在建立所在的專案內必須是唯一的。
`index` `string` 必填。此部署所屬 Index 的名稱。我們可能會將此 Index 稱為 DeployedIndex 的「原始」Index。
`displayName` `string` DeployedIndex 的顯示名稱。若建立時未提供，則使用 Index 的 displayName。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。DeployedIndex 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`privateEndpoints` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexPrivateEndpoints`)`` 僅供輸出。提供使用者透過私人服務存取，直接將請求傳送至在 Cloud 上執行的已部署索引服務的路徑。若已設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint.FIELDS.network`，系統會填入此欄位。
`indexSyncTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。DeployedIndex 可能取決於其原始 Index 上的各種資料。此外，當原始 Index 正在進行某些變更時（例如正在變更 Index 包含的內容），DeployedIndex 可能會在背景非同步更新，以反映這些變更。若此時間戳記的值至少為原始 Index 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#Index.FIELDS.update_time`，表示此 DeployedIndex 與原始 Index 已同步。若此時間戳記較舊，則若要查看此 DeployedIndex 已包含哪些更新（以及尚未包含哪些），必須使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/list#google.longrunning.Operations.ListOperations` 列出在原始 Index 上執行的作業。只有已成功完成、且 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata#FIELDS.update_time` 等於或早於此同步時間的作業，才包含在此 DeployedIndex 中。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`automaticResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources`)`` 選填。DeployedIndex 使用的資源說明，其大部分由 Agent Platform 決定，僅允許少量的額外設定。若未設定 minReplicaCount，預設值為 2（當 minReplicaCount=1 時，我們不提供 SLA）。若未設定 maxReplicaCount，預設值為 minReplicaCount。副本數上限為 1000。
`dedicatedResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`)`` 選填。專屬於 DeployedIndex 的資源說明，需要較高程度的手動設定。minReplicaCount 欄位必須設定為嚴格大於 0 的值，否則驗證會失敗。當 minReplicaCount=1 時，我們不提供 SLA。若未設定 maxReplicaCount，預設值為 minReplicaCount。副本數上限為 1000。

SMALL 分片可用的機器類型：e2-standard-2，以及 MEDIUM 與 LARGE 分片可用的所有機器類型。

MEDIUM 分片可用的機器類型：e2-standard-16，以及 LARGE 分片可用的所有機器類型。

LARGE 分片可用的機器類型：e2-highmem-16、n2d-standard-32。

n1-standard-16 與 n1-standard-32 仍可使用，但為了成本效益，我們建議使用 e2-standard-16 與 e2-highmem-16。
`enableAccessLogging` `boolean` 選填。如果為 true，私人端點的存取記錄會傳送至 Cloud Logging。

這些記錄類似標準伺服器存取記錄，包含每個 MatchRequest 的時間戳記與延遲等資訊。

請注意，記錄可能會產生費用，特別是當已部署的索引收到較高的每秒查詢數（QPS）時。啟用此選項前，請先估算費用。
`enableDatapointUpsertLogging` `boolean` 選填。如果為 true，與資料點 upsert 相關的錯誤記錄會傳送至 Cloud Logging。

在正常運作情況下，這類記錄項目應該非常罕見。不過，如果正在將不相容的資料點更新上傳至索引，短時間內可能會產生大量的記錄項目。

請注意，記錄可能會產生費用，特別是當已部署的索引收到大量的資料點 upsert 時。啟用此選項前，請先估算費用。
`deployedIndexAuthConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#DeployedIndexAuthConfig`)`` 選填。若設定此項目，會為私人端點啟用驗證。
`reservedIpRanges[]` `string` 選填。此 DeployedIndex 可使用的 VPC 網路下已保留 IP 範圍清單。

若設定此項目，我們會在提供的 IP 範圍內部署索引。否則，索引可能會部署至所提供 VPC 網路下的任何 IP 範圍。

值應為位址的名稱（<https://cloud.google.com/compute/docs/reference/rest/v1/addresses>）。範例：\['vertex-ai-ip-range'\]。

如需更多關於子網路與網路 IP 範圍的資訊，請參閱 <https://cloud.google.com/vpc/docs/subnets#manually_created_subnet_ip_ranges>。
`deploymentGroup` `string` 選填。部署群組不得超過 64 個字元（例如：'test'、'prod'）。若未設定，我們會使用 'default' 部署群組。

將 `deployment_groups` 與 `reservedIpRanges` 搭配建立，是對接的網路有多個對接範圍時的建議做法。這會讓您的部署使用可預測的 IP 空間，方便流量管理。此外，一個 deploymentGroup（'default' 除外）只能搭配相同的 reservedIpRanges 使用，也就是說，若 deploymentGroup 已搭配 reservedIpRanges：\[a, b, c\] 使用過，就不得搭配 \[a, b\] 或 \[d, e\] 使用。

注意：我們最多只支援 5 個部署群組（不含 'default'）。
`deploymentTier` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#DeploymentTier`)`` 選填。索引所部署到的部署層級。DEPLOYMENT_TIER_UNSPECIFIED 會使用系統選定的預設層級。
`pscAutomationConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PSCAutomationConfig`)`` 選填。若為 PSC 已部署索引設定此項目，部署完成後會自動建立 PSC 連線，並在 privateEndpoints.psc_automated_endpoints 中填入端點資訊。

| JSON 表示法 |
|---|
| ``` { "id": string, "index": string, "displayName": string, "createTime": string, "privateEndpoints": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexPrivateEndpoints`) }, "indexSyncTime": string, "automaticResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources`) }, "dedicatedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`) }, "enableAccessLogging": boolean, "enableDatapointUpsertLogging": boolean, "deployedIndexAuthConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#DeployedIndexAuthConfig`) }, "reservedIpRanges": [ string ], "deploymentGroup": string, "deploymentTier": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#DeploymentTier`), "pscAutomationConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PSCAutomationConfig`) } ] } ``` |

## IndexPrivateEndpoints

IndexPrivateEndpoints proto 用於提供使用者透過私人端點傳送請求的路徑（例如私人服務存取、私人服務連線）。若要透過私人服務存取傳送請求，請使用 matchGrpcAddress。若要透過私人服務連線傳送請求，請使用 serviceAttachment。
欄位 `matchGrpcAddress` `string` 僅供輸出。用於傳送 match gRPC 請求的 IP 位址。
`serviceAttachment` `string` 僅供輸出。服務附件資源的名稱。若已啟用私人服務連線，系統會填入此欄位。
`pscAutomatedEndpoints[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#PscAutomatedEndpoints`)`` 僅供輸出。若已設定 PscAutomatedConfig 且已啟用私人服務連線，系統會填入 PscAutomatedEndpoints。

| JSON 表示法 |
|---|
| ``` { "matchGrpcAddress": string, "serviceAttachment": string, "pscAutomatedEndpoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#PscAutomatedEndpoints`) } ] } ``` |

## PscAutomatedEndpoints

PscAutomatedEndpoints 定義每個 PscAutomationConfig 自動建立的轉送規則輸出。
欄位 `projectId` `string` pscAutomationConfigs 中對應的 projectId
`network` `string` pscAutomationConfigs 中對應的 network。
`matchAddress` `string` 自動化轉送規則建立的 IP 位址。

| JSON 表示法 |
|---|
| ``` { "projectId": string, "network": string, "matchAddress": string } ``` |

## DeployedIndexAuthConfig

用於設定 DeployedIndex 私人端點的驗證。
欄位 `authProvider` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#AuthProvider`)`` 定義 DeployedIndex 使用的驗證提供者。

| JSON 表示法 |
|---|
| ``` { "authProvider": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#AuthProvider`) } } ``` |

## AuthProvider

驗證提供者的設定，包括支援 [JSON Web token (JWT)](https://tools.ietf.org/html/draft-ietf-oauth-json-web-token-32)。
欄位 `audiences[]` `string` 允許存取的 JWT [audiences](https://tools.ietf.org/html/draft-ietf-oauth-json-web-token-32#section-4.1.3) 清單。包含其中任一 audiences 的 JWT 皆會被接受。
`allowedIssuers[]` `string` 允許的 JWT 發行者清單。每個項目都必須是有效的 Google 服務帳戶，格式如下：

`service-account-name@project-id.iam.gserviceaccount.com`

| JSON 表示法 |
|---|
| ``` { "audiences": [ string ], "allowedIssuers": [ string ] } ``` |

## DeploymentTier

層級封裝了延遲與輸送量等服務時間屬性。

| 列舉 ||
|---|---|
| `DEPLOYMENT_TIER_UNSPECIFIED` | 預設部署層級。 |
| `STORAGE` | 針對成本進行最佳化。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/create` | 建立 IndexEndpoint。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/delete` | 刪除 IndexEndpoint。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/deployIndex` | 將 Index 部署至此 IndexEndpoint，並在其中建立 DeployedIndex。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/get` | 取得 IndexEndpoint。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/list` | 列出 Location 中的 IndexEndpoints。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/mutateDeployedIndex` | 更新 IndexEndpoint 下現有的 DeployedIndex。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/patch` | 更新 IndexEndpoint。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/undeployIndex` | 從 IndexEndpoint 取消部署 Index，從中移除 DeployedIndex，並釋放其使用的所有資源。 |
