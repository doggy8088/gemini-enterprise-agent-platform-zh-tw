---
title: "ThresholdConfig"
original_title: "ThresholdConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

特徵監控閾值的設定。
欄位 `threshold` `Union type` 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位：`value` `number` 指定可觸發警示的閾值。如果此閾值設定是用於特徵分佈距離：1. 對於類別特徵，分佈距離是以 L-infinity 範數計算。2. 對於數值特徵，分佈距離是以 Jensen--Shannon 散度計算。每個特徵若需要監控，都必須有一個非零閾值。否則該特徵不會觸發任何警示。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // threshold "value": number // Union type } ``` |
