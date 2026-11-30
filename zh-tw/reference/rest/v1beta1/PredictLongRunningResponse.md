---
title: "PredictLongRunningResponse"
original_title: "PredictLongRunningResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictLongRunningResponse"
lastmod: "2026-09-01T18:06:28+00:00"
---

\[PredictionService.PredictLongRunning\] 的回應訊息。
欄位 `response` `Union type` 長時間執行作業的回應。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `generateVideoResponse` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateVideoResponse`)`` 影片產生預測的回應。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // response "generateVideoResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateVideoResponse`) } // Union type } ``` |
