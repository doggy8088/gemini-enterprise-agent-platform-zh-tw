---
title: "TextSentimentPredictionResult"
original_title: "TextSentimentPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextSentimentPredictionResult"
lastmod: "2026-06-09T17:56:36+00:00"
---

# TextSentimentPredictionResult

文字情感分析的預測輸出格式。
欄位 `sentiment` `integer` 介於 0（含）與 sentimentMax 標籤（含）之間的整數情感標籤，其中 0 對應最不正面情感，sentimentMax 則對應最正面情感。分數越高，文字片段中的情感越正面。注意：sentimentMax 是介於 1（含）與 10（含）之間的整數值。

| JSON 表示法 |
|---|
| ``` { "sentiment": integer } ``` |