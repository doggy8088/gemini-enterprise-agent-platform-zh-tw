---
title: "FeatureStatsAnomaly"
original_title: "FeatureStatsAnomaly"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly"
lastmod: "2026-06-09T17:56:17+00:00"
---

# FeatureStatsAnomaly

針對特定特徵在特定時間戳記產生的統計資料與異常。startTime 與 endTime 用於定義目前統計資料所屬資料集的時間範圍，例如預測流量會依時間視窗分桶為預測資料集。如果 Dataset 不是依時間視窗定義，startTime = endTime。統計資料與異常的時間戳記一定是指 endTime。原始統計資料與異常儲存在 statsUri 或 anomalyUri 中，使用 tensorflow 定義的 proto。欄位 dataStats 包含的資訊與 Agent Platform 定義的 proto 中的原始統計資料幾乎相同，供 UI 顯示。
欄位 `score` `number` 特徵重要性分數，僅在啟用跨特徵監控時才會填入。目前僅用於表示範圍在 \[0, 1\] 內的特徵歸因分數，適用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ModelDeploymentMonitoringObjectiveType.ENUM_VALUES.FEATURE_ATTRIBUTION_SKEW` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ModelDeploymentMonitoringObjectiveType.ENUM_VALUES.FEATURE_ATTRIBUTION_DRIFT`。
`statsUri` `string` 目前特徵值統計檔案在 Cloud Storage bucket 中的路徑。格式：gs:////stats。範例：gs://monitoring_bucket/featureName/stats。統計資料以二進位格式儲存，使用 Protobuf 訊息 [tensorflow.metadata.v0.FeatureNameStatistics](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/statistics.proto)。
`anomalyUri` `string` 目前特徵值異常檔案在 Cloud Storage bucket 中的路徑。格式：gs:////anomalies。範例：gs://monitoring_bucket/featureName/anomalies。統計資料以二進位格式儲存，使用 Protobuf 訊息 Anoamlies 以二進位格式儲存，使用 Protobuf 訊息 [tensorflow.metadata.v0.AnomalyInfo](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/anomalies.proto)。
`distributionDeviation` `number` 目前統計資料與基準統計資料之間的偏差。1. 對於類別特徵，分布距離以 L-inifinity norm 計算。2. 對於數值特徵，分布距離以 Jensen--Shannon divergence 計算。
`anomalyDetectionThreshold` `number` 這是偵測異常時使用的閾值。閾值可由使用者變更，因此此值可能與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig#FIELDS.value` 不同。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 產生統計資料的視窗起始時間戳記。對於時間視窗沒有意義的目標（例如 Featurestore Snapshot Monitoring），startTime 僅用於表示監控間隔，因此一定等於 (endTime - monitoringInterval)。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 產生統計資料的視窗結束時間戳記。對於時間視窗沒有意義的目標（例如 Featurestore Snapshot Monitoring），endTime 表示用來產生統計資料的資料時間戳記（例如我們為特徵值建立快照的時間戳記）。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "score": number, "statsUri": string, "anomalyUri": string, "distributionDeviation": number, "anomalyDetectionThreshold": number, "startTime": string, "endTime": string } ``` |