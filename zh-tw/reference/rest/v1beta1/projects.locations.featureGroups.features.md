---
title: "REST 資源：projects.locations.featureGroups.features"
original_title: "REST Resource: projects.locations.featureGroups.features"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features"
lastmod: "2026-06-09T17:57:11+00:00"
---

# REST 資源：projects.locations.featureGroups.features

## 資源：Feature

特徵中繼資料資訊。例如，顏色是描述蘋果的一項特徵。
欄位 `name` `string` 不可變更。特徵的名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}/features/{feature}` `projects/{project}/locations/{location}/featureGroups/{featureGroup}/features/{feature}`

最後一部分 feature 由用戶端指定。特徵長度最多可為 64 個字元，且只能由 ASCII 拉丁字母 A-Z 和 a-z、底線 (_)，以及以字母開頭的 ASCII 數字 0-9 組成。在指定的實體類型下，此值是唯一的。
`description` `string` 特徵的說明。
`valueType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.ValueType`)`` 不可變更。僅適用於 Agent Platform 特徵存放區（舊版）。特徵值的類型。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。僅適用於 Agent Platform 特徵存放區（舊版）。此 EntityType 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。僅適用於 Agent Platform 特徵存放區（舊版）。此 EntityType 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`labels` `map (key: string, value: string)` 選填。含有使用者定義中繼資料的標籤，用於整理您的特徵。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

詳情與標籤範例請參閱 <https://goo.gl/xmQnxf>。最多可將 64 個使用者標籤與一項特徵建立關聯（系統標籤除外）。" 系統保留的標籤鍵字首為 "aiplatform.googleapis.com/"，且不可變更。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。
`monitoringConfig
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig`)``

> [!WARNING]
> This item is deprecated!

選填。僅適用於 Agent Platform 特徵存放區（舊版）。已淘汰：此特徵的自訂監控設定；若未設定，使用為此特徵所屬 EntityType 定義的 monitoringConfig。只有類型為（`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.ValueType`）BOOL、STRING、DOUBLE 或 INT64 的特徵才能啟用監控。

若以 \[FeaturestoreMonitoringConfig.disabled\]\[\] = true 填入此項目，快照分析監控會停用；若指定 \[FeaturestoreMonitoringConfig.monitoring_interval\]\[\]，快照分析監控會啟用。否則，快照分析監控設定與此特徵所屬 EntityType 的設定相同。
`disableMonitoring` `boolean` 選填。僅適用於 Agent Platform 特徵存放區（舊版）。若未設定，使用為此特徵所屬 EntityType 定義的 monitoringConfig。只有類型為（`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.ValueType`）BOOL、STRING、DOUBLE 或 INT64 的特徵才能啟用監控。

若設為 true，即使 EntityType 上有設定，也會停用所有類型的資料監控。
`monitoringStats[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly`)`` 僅供輸出。僅適用於 Agent Platform 特徵存放區（舊版）。使用者請求的歷史 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#SnapshotAnalysis` 統計資料清單，依 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly#FIELDS.start_time` 遞減排序。
`monitoringStatsAnomalies[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.MonitoringStatsAnomaly`)`` 僅供輸出。僅適用於 Agent Platform 特徵存放區（舊版）。具有指定目標的歷史統計資料與異常清單。
`featureStatsAndAnomaly[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAndAnomaly`)`` 僅供輸出。僅適用於 Agent Platform 特徵存放區。歷史統計資料與異常清單。
`versionColumnName` `string` 僅適用於 Agent Platform 特徵存放區。存放此版本資料的 BigQuery 資料表／檢視表資料欄名稱。若未提供值，將使用 featureId。
`pointOfContact` `string` 負責維護此特徵的實體。可以是以逗號分隔的電子郵件地址或 URI 清單。

| JSON 表示法 |
|---|
| ``` { "name": string, "description": string, "valueType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.ValueType`), "createTime": string, "updateTime": string, "labels": { string: string, ... }, "etag": string, "monitoringConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig`) }, "disableMonitoring": boolean, "monitoringStats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly`) } ], "monitoringStatsAnomalies": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.MonitoringStatsAnomaly`) } ], "featureStatsAndAnomaly": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAndAnomaly`) } ], "versionColumnName": string, "pointOfContact": string } ``` |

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

使用者請求的歷史 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#SnapshotAnalysis` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#ImportFeaturesAnalysis` 統計資料清單，依 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly#FIELDS.start_time` 遞減排序。
欄位 `objective` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.Objective`)`` 僅供輸出。每項統計資料的目標。
`featureStatsAnomaly` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly`)`` 僅供輸出。在特定時間戳記產生的統計資料與異常。

| JSON 表示法 |
|---|
| ``` { "objective": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.Objective`), "featureStatsAnomaly": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly`) } } ``` |

### Objective

若請求中的目標同時是匯入特徵分析與快照分析，此目標可能是其中之一。否則，此目標應與請求中的目標相同。

| 列舉 ||
|---|---|
| `OBJECTIVE_UNSPECIFIED` | 若為 OBJECTIVE_UNSPECIFIED，monitoringStats 將為空。 |
| `IMPORT_FEATURE_ANALYSIS` | 統計資料由匯入特徵分析產生。 |
| `SNAPSHOT_ANALYSIS` | 統計資料由快照分析產生。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/batchCreate` | 在指定的 FeatureGroup 中批次建立特徵。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/create` | 在指定的 FeatureGroup 中建立新的特徵。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/delete` | 刪除單一特徵。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/get` | 取得單一特徵的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/list` | 列出指定 FeatureGroup 中的特徵。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/patch` | 更新單一特徵的參數。 |
