---
title: "FeatureStatsAndAnomaly"
original_title: "FeatureStatsAndAnomaly"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAndAnomaly"
lastmod: "2026-06-09T17:56:50+00:00"
---

# FeatureStatsAndAnomaly

由 FeatureMonitorJob 產生的統計資料與異常。異常僅包含漂移。
欄位 `featureId` `string` 特徵 ID。
`featureStats` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 特徵統計資料，例如直方圖分桶。格式為 tensorflow.metadata.v0.DatasetFeatureStatistics。
`distributionDeviation` `number` 目前統計資料與基準統計資料之間的偏差。1. 對於類別型特徵，分布距離以 L-infinity 範數計算。2. 對於數值型特徵，分布距離以 Jensen--Shannon 散度計算。
`driftDetectionThreshold` `number` 這是在偵測漂移時使用的閾值，設定於 FeatureMonitor.FeatureSelectionConfig.FeatureConfig.drift_threshold。
`driftDetected` `boolean` 若設為 true，表示目前的統計資料被偵測為與基準統計資料相比。
`statsTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 我們為特徵值拍攝快照以產生統計資料的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。亦接受 "Z" 以外的偏移量。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`featureMonitorJobId` `string (https://developers.google.com/discovery/v1/type-format format)` 產生此 FeatureStatsAndAnomaly 的 FeatureMonitorJob 的 ID。
`featureMonitorId` `string` 此 FeatureStatsAndAnomaly 產生所依據的 FeatureMonitor 的 ID。

| JSON 表示法 |
|---|
| ``` { "featureId": string, "featureStats": value, "distributionDeviation": number, "driftDetectionThreshold": number, "driftDetected": boolean, "statsTime": string, "featureMonitorJobId": string, "featureMonitorId": string } ``` |