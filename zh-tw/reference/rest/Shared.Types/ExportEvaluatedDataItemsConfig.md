---
title: "ExportEvaluatedDataItemsConfig"
original_title: "ExportEvaluatedDataItemsConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ExportEvaluatedDataItemsConfig"
lastmod: "2026-06-09T17:57:34+00:00"
---

# ExportEvaluatedDataItemsConfig

將測試集預測結果匯出至 BigQuery 資料表的設定。
Fields `destinationBigqueryUri` `string` 目標 BigQuery 資料表的 URI。預期格式：`bq://{projectId}:{datasetId}:{table}`

若未指定，結果會匯出至以下自動建立的 BigQuery 資料表：`{projectId}:export_evaluated_examples_{modelName}_{yyyy_MM_dd'T'HH_mm_ss_SSS'Z'}.evaluated_examples`
`overrideExistingTable` `boolean` 若為 true 且已指定匯出目的地，則會覆寫目的地的內容。否則，若匯出目的地已存在，則匯出作業會失敗。

| JSON 表示法 |
|---|
| ``` { "destinationBigqueryUri": string, "overrideExistingTable": boolean } ``` |
