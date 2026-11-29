---
title: "TabularClassificationPredictionResult"
original_title: "TabularClassificationPredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TabularClassificationPredictionResult"
lastmod: "2026-06-09T17:57:07+00:00"
---

# TabularClassificationPredictionResult

表格分類的預測輸出格式。
欄位 `classes[]` `string` 要分類的類別名稱，包含目標欄位的所有可能值。
`scores[]` `number` 模型對每個類別正確性的信心值，數值越高表示信心越高。第 N 個分數對應 classes 中的第 N 個類別。

| JSON 表示法 |
|---|
| ``` { "classes": [ string ], "scores": [ number ] } ``` |
