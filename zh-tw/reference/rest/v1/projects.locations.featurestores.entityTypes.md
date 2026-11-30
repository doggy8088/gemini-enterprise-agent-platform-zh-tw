---
title: "資源：EntityType"
original_title: "Resource: EntityType"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：EntityType

實體類型是系統中需要建模並儲存相關資訊的物件類型。例如，driver 是一種實體類型，而 driver0 是實體類型 driver 的一個執行個體。
欄位 `name` `string` 不可變更。EntityType 的名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`

最後一部分 entityType 由用戶端指定。entityType 長度最多可為 64 個字元，且只能由 ASCII 拉丁字母 A-Z 和 a-z、底線 (_)，以及以字母開頭的 ASCII 數字 0-9 組成。在指定的特徵存放區下，此值是唯一的。
`description` `string` 選填。EntityType 的說明。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 EntityType 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 EntityType 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`labels` `map (key: string, value: string)` 選填。用於組織 EntityType 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。一個 EntityType 最多可關聯 64 個使用者標籤（系統標籤除外）。" 系統保留的標籤鍵會以 "aiplatform.googleapis.com/" 為前綴，且不可變更。
`etag` `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，則會執行盲目「overwrite」更新。
`monitoringConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#FeaturestoreMonitoringConfig`)`` 選填。此 EntityType 下所有值類型為（`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.ValueType`）BOOL、STRING、DOUBLE 或 INT64 的特徵的預設監控設定。

若此項目已填入並指定 \[FeaturestoreMonitoringConfig.monitoring_interval\]，則會啟用快照分析監控。否則會停用快照分析監控。
`offlineStorageTtlDays` `integer` 選填。離線儲存空間中資料保留政策的設定。要儲存在離線儲存空間中的特徵值，以天為單位的 TTL。特徵存放區離線儲存空間會定期移除自特徵產生時間起，超過 `offlineStorageTtlDays` 的過時特徵值。若未設定（或明確設為 0），預設為 4000 天 TTL。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "description": string, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "etag": string, "monitoringConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#FeaturestoreMonitoringConfig`) }, "offlineStorageTtlDays": integer, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## FeaturestoreMonitoringConfig

Featurestore 中特徵監控方式的設定。
欄位 `snapshotAnalysis` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#SnapshotAnalysis`)`` 以快照分析為基礎的特徵監控設定。
`importFeaturesAnalysis` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#ImportFeaturesAnalysis`)`` 以 ImportFeatures 分析為基礎的特徵監控設定。
`numericalThresholdConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#ThresholdConfig`)`` 數值特徵異常偵測的門檻。此設定由所有以數值特徵（即類型為（`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.ValueType`）DOUBLE 或 INT64 的特徵）為目標的 Featurestore 監控共用。
`categoricalThresholdConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#ThresholdConfig`)`` 類別特徵異常偵測的門檻。此設定由所有以類別特徵（即類型為（`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.ValueType`）BOOL 或 STRING 的特徵）為目標的 Featurestore 監控共用。

| JSON 表示法 |
|---|
| ``` { "snapshotAnalysis": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#SnapshotAnalysis`) }, "importFeaturesAnalysis": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#ImportFeaturesAnalysis`) }, "numericalThresholdConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#ThresholdConfig`) }, "categoricalThresholdConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#ThresholdConfig`) } } ``` |

## SnapshotAnalysis

Featurestore 以快照分析為基礎的監控設定。此類分析會根據每個實體在每個 monitoringInterval 的最新特徵值快照，為每個特徵產生統計資料。
欄位 `disabled` `boolean` 快照分析的監控排程。針對 EntityType 層級設定：未設定／disabled = true 表示預設停用其下特徵的快照分析監控；否則預設以 monitoringInterval 為其下特徵啟用快照分析監控。特徵層級設定：disabled = true 表示無論 EntityType 層級設定為何，一律停用；未設定 monitoringInterval 表示採用 EntityType 層級設定；否則無論 EntityType 層級設定為何，一律以 monitoringInterval 執行快照分析監控。明確停用以快照分析為基礎的監控。
`monitoringIntervalDays` `integer` 以快照分析為基礎的監控管道執行間隔設定。此值表示天數。
`stalenessDays` `integer` 快照分析的自訂匯出特徵時間範圍。單位為一天。預設值為 3 週。最小值為 1 天。最大值為 4000 天。

| JSON 表示法 |
|---|
| ``` { "disabled": boolean, "monitoringIntervalDays": integer, "stalenessDays": integer } ``` |

## ImportFeaturesAnalysis

Featurestore 以 ImportFeature 分析為基礎的監控設定。此類分析會為每次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/importFeatureValues#google.cloud.aiplatform.v1.FeaturestoreService.ImportFeatureValues` 作業匯入的每個特徵值產生統計資料。
欄位 `state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#State`)`` 是否要為匯入特徵分析啟用／停用／沿用預設行為。
`anomalyDetectionBaseline` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#Baseline`)`` 用於對匯入特徵分析產生的統計資料進行異常偵測的基準。

| JSON 表示法 |
|---|
| ``` { "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#State`), "anomalyDetectionBaseline": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#Baseline`) } ``` |

## State

此狀態定義是否啟用 ImportFeature 分析。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 不應使用。 |
| `DEFAULT` | 是否啟用監控的預設行為。EntityType 層級設定：停用。特徵層級設定：沿用此特徵所屬 EntityType 的設定。 |
| `ENABLED` | 明確啟用匯入特徵分析。EntityType 層級設定：預設為其下所有特徵啟用匯入特徵分析。特徵層級設定：無論 EntityType 層級設定為何，一律啟用匯入特徵分析。 |
| `DISABLED` | 明確停用匯入特徵分析。EntityType 層級設定：預設為其下所有特徵停用匯入特徵分析。特徵層級設定：無論 EntityType 層級設定為何，一律停用匯入特徵分析。 |

## Baseline

定義要對每次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/importFeatureValues#google.cloud.aiplatform.v1.FeaturestoreService.ImportFeatureValues` 作業匯入的特徵值進行異常偵測的基準。

| 列舉 ||
|---|---|
| `BASELINE_UNSPECIFIED` | 不應使用。 |
| `LATEST_STATS` | 選擇由最近一次快照分析或上一次匯入特徵分析產生的統計資料中較晚的一份。若兩者皆不存在，則略過異常偵測，僅產生一份統計資料。 |
| `MOST_RECENT_SNAPSHOT_STATS` | 若存在，使用由最近一次快照分析產生的統計資料。 |
| `PREVIOUS_IMPORT_FEATURES_STATS` | 若存在，使用由上一次匯入特徵分析產生的統計資料。 |

## ThresholdConfig

Featurestore 監控門檻的設定。
欄位 `threshold` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`value` `number` 指定可觸發快訊的門檻值。1. 對於類別特徵，分佈距離以 L-無窮範數計算。2. 對於數值特徵，分佈距離以 Jensen--Shannon 散度計算。若特徵需要監控，每個特徵都必須有非零門檻。否則不會為該特徵觸發任何快訊。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // threshold "value": number // Union type } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/create` | 在指定的 Featurestore 中建立新的 EntityType。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/delete` | 刪除單一 EntityType。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/deleteFeatureValues` | 從 Featurestore 刪除特徵值。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/exportFeatureValues` | 從目標 EntityType 的所有實體匯出特徵值。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/get` | 取得單一 EntityType 的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/getIamPolicy` | 取得資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/importFeatureValues` | 從來源儲存空間將特徵值匯入 Featurestore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/list` | 列出指定 Featurestore 中的 EntityType。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/patch` | 更新單一 EntityType 的參數。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/readFeatureValues` | 讀取 EntityType 中特定實體的特徵值。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/setIamPolicy` | 設定指定資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/streamingReadFeatureValues` | 讀取多個實體的特徵值。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes/writeFeatureValues` | 寫入 EntityType 中一或多個實體的特徵值。 |
