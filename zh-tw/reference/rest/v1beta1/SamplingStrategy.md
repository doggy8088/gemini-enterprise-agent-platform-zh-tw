---
title: "SamplingStrategy"
original_title: "SamplingStrategy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SamplingStrategy"
lastmod: "2026-06-09T17:56:36+00:00"
---

# SamplingStrategy

用於記錄的取樣策略，可同時用於訓練與預測資料集。
欄位 `randomSampleConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SamplingStrategy#RandomSampleConfig`)`` 隨機取樣設定。日後將支援更多取樣策略。

| JSON 表示法 |
|---|
| ``` { "randomSampleConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SamplingStrategy#RandomSampleConfig`) } } ``` |

## RandomSampleConfig

系統會隨機選取請求。
欄位 `sampleRate` `number` 取樣率 (0, 1\]

| JSON 表示法 |
|---|
| ``` { "sampleRate": number } ``` |
