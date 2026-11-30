---
title: "FeatureSelectionConfig"
original_title: "FeatureSelectionConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelectionConfig"
lastmod: "2026-06-09T17:57:02+00:00"
---

# FeatureSelectionConfig

FeatureMonitor 的特徵選取設定。
欄位 `featureConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelectionConfig#FeatureConfig`)`` 選填。待監控的特徵清單，以及各特徵的漂移閾值。

| JSON 表示法 |
|---|
| ``` { "featureConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelectionConfig#FeatureConfig`) } ] } ``` |

## FeatureConfig

特徵設定。
欄位 `featureId` `string` 必填。特徵資源的 ID。特徵資源名稱的最後一個組成部分。
`driftThreshold` `number` 選填。漂移閾值。若與基準資料計算出的差異大於閾值，則視為該特徵已發生漂移。若未提供，閾值預設為 0.3。必須介於 \[0, 1) 範圍內。

| JSON 表示法 |
|---|
| ``` { "featureId": string, "driftThreshold": number } ``` |