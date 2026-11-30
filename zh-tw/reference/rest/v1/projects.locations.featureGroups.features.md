---
title: "REST 資源：projects.locations.featureGroups.features"
original_title: "REST Resource: projects.locations.featureGroups.features"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features"
lastmod: "2026-06-09T17:56:36+00:00"
---

# REST 資源：projects.locations.featureGroups.features

## 資源：Feature

特徵中繼資料資訊。例如，顏色是描述蘋果的一項特徵。
欄位 `name` `string` 不可變更。特徵的名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}/features/{feature}` `projects/{project}/locations/{location}/featureGroups/{featureGroup}/features/{feature}`

最後一部分 feature 由用戶端指定。特徵長度最多可為 64 個字元，且只能由 ASCII 拉丁字母 A-Z 和 a-z、底線 (_)，以及以字母開頭的 ASCII 數字 0-9 組成。在指定的實體類型下，此值是唯一的。
`description` `string` 特徵的說明。
`valueType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.ValueType`)`` 不可變更。僅適用於 Agent Platform 特徵存放區（舊版）。特徵值的類型。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。僅適用於 Agent Platform 特徵存放區（舊版）。此 EntityType 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。僅適用於 Agent Platform 特徵存放區（舊版）。此 EntityType 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`labels` `map (key: string, value: string)` 選填。含有使用者定義中繼資料的標籤，用於整理您的特徵。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

詳情與標籤範例請參閱 <https://goo.gl/xmQnxf>。最多可將 64 個使用者標籤與一項特徵建立關聯（系統標籤除外）。" 系統保留的標籤鍵字首為 "aiplatform.googleapis.com/"，且不可變更。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。
`disableMonitoring` `boolean` 選填。僅適用於 Agent Platform 特徵存放區（舊版）。若未設定，使用為此特徵所屬 EntityType 定義的 monitoringConfig。只有類型為（`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.ValueType`）BOOL、STRING、DOUBLE 或 INT64 的特徵才能啟用監控。

若設為 true，即使 EntityType 上有設定，也會停用所有類型的資料監控。
`monitoringStatsAnomalies[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.MonitoringStatsAnomaly`)`` 僅供輸出。僅適用於 Agent Platform 特徵存放區（舊版）。具有指定目標的歷史統計資料與異常清單。
`versionColumnName` `string` 僅適用於 Agent Platform 特徵存放區。存放此版本資料的 BigQuery 資料表／檢視表資料欄名稱。若未提供值，將使用 featureId。
`pointOfContact` `string` 負責維護此特徵的實體。可以是以逗號分隔的電子郵件地址或 URI 清單。

| JSON 表示法 |
|---|
| ``` { "name": string, "description": string, "valueType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.ValueType`), "createTime": string, "updateTime": string, "labels": { string: string, ... }, "etag": string, "disableMonitoring": boolean, "monitoringStatsAnomalies": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.MonitoringStatsAnomaly`) } ], "versionColumnName": string, "pointOfContact": string } ``` |

### ValueType

僅適用於 Agent Platform 舊版特徵存放區。一種列舉，表示特徵的值類型。

| 列舉 ||
|---|---|
| `VALUE_TYPE_UNSPECIFIED` | 值類型未指定。 |
| `BOOL` | 用於布林值的特徵。 |
| `BOOL_ARRAY` | 用於布林值清單的特徵。 |
| `DOUBLE` | 用於雙精度浮點數的特徵。 |
| `DOUBLE_ARRAY` | 用於雙精度浮點數清單的特徵。 |
| `INT64` | 用於 INT64 的特徵。 |
| `INT64_ARRAY` | 用於 INT64 清單的特徵。 |
| `STRING` | 用於字串的特徵。 |
| `STRING_ARRAY` | 用於字串清單的特徵。 |
| `BYTES` | 用於位元組的特徵。 |
| `STRUCT` | 用於結構體的特徵。 |

### MonitoringStatsAnomaly

使用者請求的歷史 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#SnapshotAnalysis` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes#ImportFeaturesAnalysis` 統計資料清單，依 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.FeatureStatsAnomaly.FIELDS.start_time` 遞減排序。
欄位 `objective` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.Objective`)`` 僅供輸出。每項統計資料的目標。
`featureStatsAnomaly` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.FeatureStatsAnomaly`)`` 僅供輸出。在特定時間戳記產生的統計資料與異常。

| JSON 表示法 |
|---|
| ``` { "objective": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.Objective`), "featureStatsAnomaly": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.FeatureStatsAnomaly`) } } ``` |

### Objective

若請求中的目標同時是匯入特徵分析與快照分析，此目標可能是其中之一。否則，此目標應與請求中的目標相同。

| 列舉 ||
|---|---|
| `OBJECTIVE_UNSPECIFIED` | 若為 OBJECTIVE_UNSPECIFIED，monitoringStats 將為空。 |
| `IMPORT_FEATURE_ANALYSIS` | 統計資料由匯入特徵分析產生。 |
| `SNAPSHOT_ANALYSIS` | 統計資料由快照分析產生。 |

### FeatureStatsAnomaly

在特定時間戳記為特定特徵產生的統計資料與異常。startTime 與 endTime 用於定義目前統計資料所屬資料集的時間範圍，例如預測流量會依時間窗分 bucket 成預測資料集。若資料集不是以時間窗定義，startTime = endTime。統計資料與異常的時間戳記一定是指 endTime。原始統計資料與異常存放於 statsUri 或 anomalyUri 中的 tensorflow 定義 proto。dataStats 欄位包含與 Agent Platform 定義之 proto 中的原始統計資料幾乎相同的資訊，供 UI 顯示。
欄位 `score` `number` 特徵重要性分數，僅在啟用跨特徵監控時填入。目前僅用於表示範圍在 \[0, 1\] 內的特徵歸因分數，適用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#ModelDeploymentMonitoringObjectiveType.ENUM_VALUES.FEATURE_ATTRIBUTION_SKEW` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#ModelDeploymentMonitoringObjectiveType.ENUM_VALUES.FEATURE_ATTRIBUTION_DRIFT`。
`statsUri` `string` Cloud Storage 值區中目前特徵值的統計資料檔案路徑。格式：gs:////stats。範例：gs://monitoring_bucket/featureName/stats。統計資料以二進位格式存放，使用 Protobuf 訊息 [tensorflow.metadata.v0.FeatureNameStatistics](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/statistics.proto)。
`anomalyUri` `string` Cloud Storage 值區中目前特徵值的異常檔案路徑。格式：gs:////anomalies。範例：gs://monitoring_bucket/featureName/anomalies。統計資料以二進位格式存放，使用 Protobuf 訊息；異常以二進位格式存放，使用 Protobuf 訊息 [tensorflow.metadata.v0.AnomalyInfo](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/anomalies.proto)。
`distributionDeviation` `number` 目前統計資料與基準統計資料之間的偏差。1. 對於類別特徵，分布距離以 L-無窮範數計算。2. 對於數值特徵，分布距離以 Jensen--Shannon 散度計算。
`anomalyDetectionThreshold` `number` 這是偵測異常時使用的閾值。使用者可以變更閾值，因此此值可能與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs#ThresholdConfig.FIELDS.value` 不同。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 產生統計資料之時間窗的開始時間戳記。對於時間窗不具意義的目標（例如 Featurestore 快照監控），startTime 僅用於表示監控間隔，因此一定等於 (endTime - monitoringInterval)。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 產生統計資料之時間窗的結束時間戳記。對於時間窗不具意義的目標（例如 Featurestore 快照監控），endTime 表示用來產生統計資料之資料的時間戳記（例如我們為特徵值拍攝快照的時間戳記）。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。

| JSON 表示法 |
|---|
| ``` { "score": number, "statsUri": string, "anomalyUri": string, "distributionDeviation": number, "anomalyDetectionThreshold": number, "startTime": string, "endTime": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features/batchCreate` | 在指定的 FeatureGroup 中批次建立特徵。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features/create` | 在指定的 FeatureGroup 中建立新的特徵。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features/delete` | 刪除單一特徵。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features/get` | 取得單一特徵的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features/list` | 列出指定 FeatureGroup 中的特徵。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features/patch` | 更新單一特徵的參數。 |