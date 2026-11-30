---
title: "資源：FeatureOnlineStore"
original_title: "Resource: FeatureOnlineStore"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：FeatureOnlineStore

Agent Platform 特徵線上存放區提供集中式存放庫，可低延遲地提供 ML 特徵與 embedding 索引。特徵線上存放區是頂層容器。
欄位 `name` `string` 識別碼。FeatureOnlineStore 的名稱。格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 FeatureOnlineStore 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 FeatureOnlineStore 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`etag` `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。
`labels` `map (key: string, value: string)` 選填。含有使用者定義中繼資料的標籤，用於整理您的 FeatureOnlineStore。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

詳情與標籤範例請參閱 <https://goo.gl/xmQnxf>。最多可將 64 個使用者標籤與一個 FeatureOnlineStore 建立關聯（系統標籤除外）。" 系統保留的標籤鍵字首為 "aiplatform.googleapis.com/"，且不可變更。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#State`)`` 僅供輸出。featureOnlineStore 的狀態。
`dedicatedServingEndpoint` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#DedicatedServingEndpoint`)`` 選填。此 FeatureOnlineStore 的專用服務端點，與一般的 Vertex 服務端點不同。
`embeddingManagement
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#EmbeddingManagement`)``

> [!WARNING]
> This item is deprecated!

選填。已淘汰：此欄位已不再需要，指定 Optimized 儲存類型時會自動啟用 embedding 管理。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 選填。用於資料儲存的客戶管理加密金鑰規格。若已設定，線上存放區將由此金鑰保護。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。
`storage_type` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `bigtable` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#Bigtable`)`` 包含將建立的 Cloud Bigtable 執行個體設定，用於為此 FeatureOnlineStore 下的所有 FeatureView 提供 featureValues 服務。
`optimized` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#Optimized`)`` 包含將建立的 Optimized 存放區設定，用於為此 FeatureOnlineStore 下的所有 FeatureView 提供 featureValues 服務。選擇 Optimized 儲存類型時，需將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig#FIELDS.enable_private_service_connect` 設為使用私人端點。否則預設會使用公開端點。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "etag": string, "labels": { string: string, ... }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#State`), "dedicatedServingEndpoint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#DedicatedServingEndpoint`) }, "embeddingManagement": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#EmbeddingManagement`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean, // storage_type "bigtable": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#Bigtable`) }, "optimized": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#Optimized`) } // Union type } ``` |

## Bigtable

欄位 `autoScaling` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#AutoScaling`)`` 必填。套用至 Bigtable 執行個體的自動調整設定。
`enableDirectBigtableAccess` `boolean` 選填。若為 true，啟用對 Bigtable 執行個體的直接存取。
`bigtableMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#BigtableMetadata`)`` 僅供輸出。Bigtable 執行個體的中繼資料。僅供輸出。
`zone` `string` 選填。要佈建主要 Bigtable 執行個體底層 Bigtable 叢集的區域。只需提供區域。例如，只應提供 "us-central1-a"。

| JSON 表示法 |
|---|
| ``` { "autoScaling": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#AutoScaling`) }, "enableDirectBigtableAccess": boolean, "bigtableMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#BigtableMetadata`) }, "zone": string } ``` |

## AutoScaling

欄位 `minNodeCount` `integer` 必填。要縮減至的節點數量下限。必須大於或等於 1。
`maxNodeCount` `integer` 必填。要擴充至的節點數量上限。必須大於或等於 minNodeCount，且小於或等於 minNodeCount 的 10 倍。
`cpuUtilizationTarget` `integer` 選填。叢集 CPU 容量的百分比。可介於 10% 至 80%。當叢集的 CPU 使用率超過您設定的目標時，Bigtable 會立即在叢集新增節點。當 CPU 使用率大幅低於目標時，Bigtable 會移除節點。若未設定，預設為 50%。

| JSON 表示法 |
|---|
| ``` { "minNodeCount": integer, "maxNodeCount": integer, "cpuUtilizationTarget": integer } ``` |

## BigtableMetadata

Bigtable 執行個體的中繼資料。供直接讀取租戶專案中 Bigtable 的存取使用。
欄位 `tenantProjectId` `string` 租戶專案 ID。
`instanceId` `string` Cloud Bigtable 執行個體 ID。
`tableId` `string` Cloud Bigtable 資料表 ID。

| JSON 表示法 |
|---|
| ``` { "tenantProjectId": string, "instanceId": string, "tableId": string } ``` |

## Optimized

此類型沒有欄位。
Optimized 儲存類型

## State

featureOnlineStore 可能的狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。此值未使用。 |
| `STABLE` | featureOnlineStore 設定未更新且欄位反映 featureOnlineStore 目前設定時的狀態。此狀態下的 featureOnlineStore 可使用。 |
| `UPDATING` | featureOnlineStore 設定更新時的狀態。更新期間，欄位反映 featureOnlineStore 的原始設定或更新後的設定。此狀態下的 featureOnlineStore 仍可使用。 |

## DedicatedServingEndpoint

此 FeatureOnlineStore 的專用服務端點。只有在選擇 Optimized 儲存類型時才需要設定。預設會佈建公開端點。
欄位 `publicEndpointDomainName` `string` 僅供輸出。此欄位將填入要供此 FeatureOnlineStore 使用的網域名稱
`privateServiceConnectConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`)`` 選填。私人服務連線設定。私人服務連線僅適用於 Optimized 儲存類型，目前不適用於 embedding 管理。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig#FIELDS.enable_private_service_connect` 設為 true，客戶將使用私人服務連線傳送請求。否則，連線將設為公開端點。
`serviceAttachment` `string` 僅供輸出。服務附件資源的名稱。若已啟用私人服務連線，且已建立 FeatureViewSync，則會填入此欄位。

| JSON 表示法 |
|---|
| ``` { "publicEndpointDomainName": string, "privateServiceConnectConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`) }, "serviceAttachment": string } ``` |

## EmbeddingManagement

> [!WARNING]
> This item is deprecated!

已淘汰：此子訊息已不再需要，指定 Optimized 儲存類型時會自動啟用 embedding 管理。包含 embedding 管理的設定。
欄位 `enabled` `boolean` 選填。不可變更。是否在此 FeatureOnlineStore 中啟用 embedding 管理。建立後即不可變更，以確保 FeatureOnlineStore 的可用性。

| JSON 表示法 |
|---|
| ``` { "enabled": boolean } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores/create` | 在指定的專案與位置建立新的 FeatureOnlineStore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores/delete` | 刪除單一 FeatureOnlineStore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores/get` | 取得單一 FeatureOnlineStore 的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores/getIamPolicy` | 取得資源的存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores/list` | 列出指定專案與位置中的 FeatureOnlineStore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores/patch` | 更新單一 FeatureOnlineStore 的參數。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores/setIamPolicy` | 在指定資源上設定存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |
