---
title: "FeaturestoreMonitoringConfig"
original_title: "FeaturestoreMonitoringConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

Featurestore 中特徵監控方式的設定。
欄位 `snapshotAnalysis` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#SnapshotAnalysis`)`` 快照分析式特徵監控的設定。
`importFeaturesAnalysis` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#ImportFeaturesAnalysis`)`` 匯入特徵分析式特徵監控的設定。
`numericalThresholdConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#ThresholdConfig`)`` 數值型特徵異常偵測的閾值。此設定由 Featurestore Monitoring 針對數值型特徵的所有目標共用（即類型 (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.ValueType`) 為 DOUBLE 或 INT64 的特徵）。
`categoricalThresholdConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#ThresholdConfig`)`` 類別型特徵異常偵測的閾值。此設定由 Featurestore Monitoring 針對類別型特徵的所有類型共用（即類型 (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.ValueType`) 為 BOOL 或 STRING 的特徵）。

| JSON 表示法 |
|---|
| ``` { "snapshotAnalysis": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#SnapshotAnalysis`) }, "importFeaturesAnalysis": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#ImportFeaturesAnalysis`) }, "numericalThresholdConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#ThresholdConfig`) }, "categoricalThresholdConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#ThresholdConfig`) } } ``` |

## SnapshotAnalysis

Featurestore 快照分析式監控的設定。此類分析會根據每個實體最新特徵值的快照（每隔 monitoringInterval 擷取一次），為每個特徵產生統計資料。
欄位 `disabled` `boolean` 快照分析的監控排程。EntityType 層級設定：未設定／disabled = true 表示預設停用其下特徵的快照分析監控；否則預設啟用其下特徵的快照分析監控，並使用 monitoringInterval。特徵層級設定：disabled = true 表示無論 EntityType 層級設定為何，一律停用；未設定 monitoringInterval 表示沿用 EntityType 層級設定；否則無論 EntityType 層級設定為何，一律以 monitoringInterval 執行快照分析監控。明確停用快照分析式監控。
`monitoringInterval
(deprecated)` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)``

> [!WARNING]
> This item is deprecated!

快照分析式監控管線執行間隔的設定。此值會進位為整天。若在建立／更新 EntityTypes／Features 時同時設定了 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#SnapshotAnalysis.FIELDS.monitoring_interval_days` 與已淘汰的 `monitoringInterval` 欄位，將使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#SnapshotAnalysis.FIELDS.monitoring_interval_days`。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`monitoringIntervalDays` `integer` 快照分析式監控管線執行間隔的設定。此值表示天數。
`stalenessDays` `integer` 快照分析自訂匯出特徵的時間範圍。單位為一天。預設值為 3 週。最小值為 1 天。最大值為 4000 天。

| JSON 表示法 |
|---|
| ``` { "disabled": boolean, "monitoringInterval": string, "monitoringIntervalDays": integer, "stalenessDays": integer } ``` |

## ImportFeaturesAnalysis

Featurestore 匯入特徵分析式監控的設定。此類分析會為每次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/importFeatureValues#google.cloud.aiplatform.v1beta1.FeaturestoreService.ImportFeatureValues` 作業匯入的每個特徵值產生統計資料。
欄位 `state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#State`)`` 是否啟用／停用／繼承匯入特徵分析的預設行為。
`anomalyDetectionBaseline` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#Baseline`)`` 用於對匯入特徵分析產生的統計資料進行異常偵測的基準。

| JSON 表示法 |
|---|
| ``` { "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#State`), "anomalyDetectionBaseline": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeaturestoreMonitoringConfig#Baseline`) } ``` |

## State

此狀態定義是否啟用 ImportFeature 分析。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 不應使用此值。 |
| `DEFAULT` | 是否啟用監控的預設行為。EntityType 層級設定：停用。特徵層級設定：繼承自該特徵所屬 EntityType 的設定。 |
| `ENABLED` | 明確啟用匯入特徵分析。EntityType 層級設定：預設為其下所有特徵啟用匯入特徵分析。特徵層級設定：無論 EntityType 層級設定為何，一律啟用匯入特徵分析。 |
| `DISABLED` | 明確停用匯入特徵分析。EntityType 層級設定：預設為其下所有特徵停用匯入特徵分析。特徵層級設定：無論 EntityType 層級設定為何，一律停用匯入特徵分析。 |

## Baseline

定義用於對每次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/importFeatureValues#google.cloud.aiplatform.v1beta1.FeaturestoreService.ImportFeatureValues` 作業匯入的特徵值進行異常偵測的基準。

| 列舉 ||
|---|---|
| `BASELINE_UNSPECIFIED` | 不應使用此值。 |
| `LATEST_STATS` | 選擇由最近一次快照分析或前一次匯入特徵分析所產生的統計資料中較晚者。若兩者皆不存在，則略過異常偵測，僅產生統計資料。 |
| `MOST_RECENT_SNAPSHOT_STATS` | 若存在最近一次快照分析所產生的統計資料，則使用該統計資料。 |
| `PREVIOUS_IMPORT_FEATURES_STATS` | 若存在前一次匯入特徵分析所產生的統計資料，則使用該統計資料。 |

## ThresholdConfig

Featurestore Monitoring 閾值的設定。
欄位 `threshold` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`value` `number` 指定可觸發警示的閾值。1. 對於類別型特徵，分布距離以 L-無限範數計算。2. 對於數值型特徵，分布距離以 Jensen--Shannon 散度計算。每個特徵若需監控，必須有非零閾值。否則不會針對該特徵觸發任何警示。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // threshold "value": number // Union type } ``` |