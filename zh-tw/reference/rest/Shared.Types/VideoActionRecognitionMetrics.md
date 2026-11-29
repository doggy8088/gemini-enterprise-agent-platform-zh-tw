---
title: "VideoActionRecognitionMetrics"
original_title: "VideoActionRecognitionMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionRecognitionMetrics"
lastmod: "2026-06-09T17:57:07+00:00"
---

# VideoActionRecognitionMetrics

影片動作辨識的模型評估指標。
欄位 `videoActionMetrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionMetrics`)`` 精確率時間窗長度為 1s、2s、3s 的指標項目。
`evaluatedActionCount` `integer` 用於建立此評估的真實動作數量。

| JSON 表示法 |
|---|
| ``` { "videoActionMetrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoActionMetrics`) } ], "evaluatedActionCount": integer } ``` |
