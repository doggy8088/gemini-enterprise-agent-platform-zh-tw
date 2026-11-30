---
title: "FeatureStatsAndAnomalySpec"
original_title: "FeatureStatsAndAnomalySpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAndAnomalySpec"
lastmod: "2026-06-09T17:57:24+00:00"
---

# FeatureStatsAndAnomalySpec

定義如何選取要填入回應中的 FeatureStatsAndAnomaly。若有設定，會根據此規格擷取由 FeatureMonitor 產生的 FeatureStatsAndAnomaly。
欄位 `statsTimeRange` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`)`` 選填。若有設定，傳回在 \[startTime, endTime) 之間產生的所有統計資料。若有設定 latestStatsCount，則傳回 statsTimeRange 內最新 count 筆統計資料。
`latestStatsCount` `integer` 選填。若有設定，傳回最新 count 筆統計資料。有效值為 \[0, 100\]。若有設定 statsTimeRange，則傳回 statsTimeRange 內最新 count 筆統計資料。

| JSON 表示法 |
|---|
| ``` { "statsTimeRange": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`) }, "latestStatsCount": integer } ``` |