---
title: "TftFeatureImportance"
original_title: "TftFeatureImportance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TftFeatureImportance"
lastmod: "2026-06-09T17:56:17+00:00"
---

# TftFeatureImportance

欄位 `contextWeights[]` `number` TFT 特徵重要性值。{context/horizon/attribute} 的每一對都應具有相同的形狀，因為權重與資料欄名稱相對應。
`contextColumns[]` `string` `horizonWeights[]` `number` `horizonColumns[]` `string` `attributeWeights[]` `number` `attributeColumns[]` `string`

| JSON 表示法 |
|---|
| ``` { "contextWeights": [ number ], "contextColumns": [ string ], "horizonWeights": [ number ], "horizonColumns": [ string ], "attributeWeights": [ number ], "attributeColumns": [ string ] } ``` |