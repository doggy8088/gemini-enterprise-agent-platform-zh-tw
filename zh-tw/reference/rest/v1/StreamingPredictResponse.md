---
title: "StreamingPredictResponse"
original_title: "StreamingPredictResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/StreamingPredictResponse"
lastmod: "2026-06-09T17:57:34+00:00"
---

# StreamingPredictResponse

`PredictionService.StreamingPredict` 的回應訊息。
欄位 `outputs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Tensor`)`` 預測輸出。
`parameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Tensor`)`` 控制預測的參數。

| JSON 表示法 |
|---|
| ``` { "outputs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Tensor`) } ], "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Tensor`) } } ``` |