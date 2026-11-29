---
title: "WindowConfig"
original_title: "WindowConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/WindowConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

包含用於在時間序列訓練中產生滑動視窗的策略設定。視窗是由一組資料列組成，包含預測時間點之前的上下文，以及之後的預測範圍。每個視窗對應的資料列會標示預測範圍的開始。每個視窗會作為訓練／評估的輸入範例。
欄位 `strategy` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `column` `string` 應使用來產生滑動視窗的資料行名稱。該資料行應包含布林值或字串布林值；若該資料列的值為 True，系統會產生一個以該資料列為預測範圍起點的滑動視窗。該資料行不會用作訓練特徵。
`strideLength` `string (https://developers.google.com/discovery/v1/type-format format)` 用於產生輸入範例的步長。在同一個時間序列中，每隔 {$STRIDE_LENGTH} 行就會用來產生一個滑動視窗。
`maxCount` `string (https://developers.google.com/discovery/v1/type-format format)` 應在所有時間序列中產生的視窗數量上限。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // strategy "column": string, "strideLength": string, "maxCount": string // Union type } ``` |
