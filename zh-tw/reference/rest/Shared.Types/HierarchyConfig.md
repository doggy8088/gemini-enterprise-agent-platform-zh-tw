---
title: "HierarchyConfig"
original_title: "HierarchyConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HierarchyConfig"
lastmod: "2026-06-09T17:57:11+00:00"
---

# HierarchyConfig

定義時間序列與參數之間的階層關係的設定，用於階層式預測策略。
欄位 `groupColumns[]` `string` 定義時間序列階層的時間序列屬性欄位名稱清單。僅支援一層階層，例如商店階層使用「region」，產品階層使用「department」。若指定多個欄位，時間序列會依其組合值分組，例如「color」與「size」對應（「blue」、「large」），最多接受 5 個欄位。若未指定群組欄位，所有時間序列均視為屬於同一群組。
`groupTotalWeight` `number` 同一群組內時間序列彙總預測的損失權重。
`temporalTotalWeight` `number` 單一時間序列在預測範圍內彙總預測的損失權重。
`groupTemporalTotalWeight` `number` 同一階層群組內在預測範圍與時間序列兩方面彙總預測的損失權重。

| JSON 表示法 |
|---|
| ``` { "groupColumns": [ string ], "groupTotalWeight": number, "temporalTotalWeight": number, "groupTemporalTotalWeight": number } ``` |