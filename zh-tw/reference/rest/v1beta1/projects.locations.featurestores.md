---
title: "REST 資源：projects.locations.featurestores"
original_title: "REST Resource: projects.locations.featurestores"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores"
lastmod: "2026-06-09T17:57:07+00:00"
---

# REST 資源：projects.locations.featurestores

## 資源：Featurestore

Agent Platform 特徵存放區提供集中式存放庫，用於組織、儲存與提供 ML 特徵。Featurestore 是特徵及其值的頂層容器。
欄位 `name` `string` 僅供輸出。Featurestore 的名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Featurestore 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Featurestore 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`etag` `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，則會執行盲目「overwrite」更新。
`labels` `map (key: string, value: string)` 選填。用於組織 Featurestore 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。一個 Featurestore 最多可關聯 64 個使用者標籤（系統標籤除外）。" 系統保留的標籤鍵會以 "aiplatform.googleapis.com/" 為前綴，且不可變更。
`onlineServingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores#OnlineServingConfig`)`` 選填。線上儲存資源的設定。此欄位不應與 `OnlineStoreReplicationConfig` 欄位共存。若此欄位與 OnlineStoreReplicationConfig 皆未設定，特徵存放區將沒有線上存放區，且無法用於線上服務。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores#State`)`` 僅供輸出。特徵存放區的狀態。
`onlineStorageTtlDays` `integer` 選填。要儲存在線上服務儲存空間中的特徵值，以天為單位的 TTL。特徵存放區線上儲存空間會定期移除自特徵產生時間起，超過 `onlineStorageTtlDays` 的過時特徵值。請注意，對於特徵存放區下的每個 EntityType，`onlineStorageTtlDays` 應小於或等於 `offlineStorageTtlDays`。若未設定，預設為 4000 天
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 選填。資料儲存空間的客戶自管加密金鑰規格。若設定此項目，線上與離線資料儲存空間都將由這個金鑰保護。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "etag": string, "labels": { string: string, ... }, "onlineServingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores#OnlineServingConfig`) }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores#State`), "onlineStorageTtlDays": integer, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## OnlineServingConfig

OnlineServingConfig 會指定佈建線上服務資源的詳細資料。
欄位 `fixedNodeCount` `integer` 線上存放區的節點數量。節點數量不會自動調整規模，但您可以手動更新節點數量。若設為 0，特徵存放區將沒有線上存放區，且無法用於線上服務。
`scaling` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores#Scaling`)`` 線上服務調整規模設定。`fixedNodeCount` 與 `scaling` 只能設定其中一個。設定其中一個會重設另一個。

| JSON 表示法 |
|---|
| ``` { "fixedNodeCount": integer, "scaling": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores#Scaling`) } } ``` |

## Scaling

線上服務調整規模設定。若 minNodeCount 與 maxNodeCount 設為相同的值，叢集將設定為固定的節點數量（不自動調整規模）。
欄位 `minNodeCount` `integer` 必填。要縮減到的節點數量下限。必須大於或等於 1。
`maxNodeCount` `integer` 要擴充到的節點數量上限。必須大於 minNodeCount，且小於或等於 'minNodeCount' 的 10 倍。
`cpuUtilizationTarget` `integer` 選填。Autoscaler 應嘗試達到的 CPU 使用率。此數字的範圍為 0（無使用率）到 100（完全使用率），並限制在 10 到 80 之間。當叢集的 CPU 使用率超過您設定的目標時，Bigtable 會立即為叢集新增節點。當 CPU 使用率大幅低於目標時，Bigtable 會移除節點。若未設定或設為 0，預設為 50。

| JSON 表示法 |
|---|
| ``` { "minNodeCount": integer, "maxNodeCount": integer, "cpuUtilizationTarget": integer } ``` |

## State

特徵存放區可能具有的狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。此值未使用。 |
| `STABLE` | 特徵存放區設定未更新、且欄位反映特徵存放區目前設定時的狀態。在此狀態下，特徵存放區可供使用。 |
| `UPDATING` | 特徵存放區設定正在更新時的狀態。更新期間，欄位會反映特徵存放區的原始設定或更新後的設定。例如，`onlineServingConfig.fixed_node_count` 可能需要數分鐘才能更新。更新進行期間，特徵存放區處於 UPDATING 狀態，而 `fixedNodeCount` 的值可能是原始值或更新後的值，視作業進度而定。在更新完成之前，實際節點數量仍可能是 `fixedNodeCount` 的原始值。在此狀態下，特徵存放區仍可供使用。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/batchReadFeatureValues` | 從 Featurestore 批次讀取特徵值。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/create` | 在指定的專案與位置中建立新的 Featurestore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/delete` | 刪除單一 Featurestore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/get` | 取得單一 Featurestore 的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/getIamPolicy` | 取得資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/list` | 列出指定專案與位置中的 Featurestore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/patch` | 更新單一 Featurestore 的參數。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/searchFeatures` | 在指定專案中搜尋符合查詢的特徵。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/setIamPolicy` | 設定指定資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |
