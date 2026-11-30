---
title: "TimeSeriesData"
original_title: "TimeSeriesData"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesData"
lastmod: "2026-06-09T17:56:40+00:00"
---

# TimeSeriesData

儲存在 TensorboardTimeSeries 中的所有資料。
欄位 `tensorboardTimeSeriesId` `string` 必要。TensorboardTimeSeries 的 ID，將成為 TensorboardTimeSeries 資源名稱的最後一個組成部分
`valueType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#ValueType`)`` 必要。不可變更。此時間序列的值類型。此時間序列資料中的所有值都必須符合此值類型。
`values[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint`)`` 必要。此時間序列中的資料點。

| JSON 表示法 |
|---|
| ``` { "tensorboardTimeSeriesId": string, "valueType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#ValueType`), "values": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint`) } ] } ``` |
