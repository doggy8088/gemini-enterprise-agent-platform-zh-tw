---
title: "BigQuerySource"
original_title: "BigQuerySource"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource"
lastmod: "2026-06-09T17:57:02+00:00"
---

# BigQuerySource

輸入內容的 BigQuery 位置。
欄位 `inputUri` `string` 必填。指向資料表的 BigQuery URI，最多 2000 個字元。可接受的格式：

- BigQuery 路徑。例如：`bq://projectId.bqDatasetId.bqTableId`。

| JSON 表示法 |
|---|
| ``` { "inputUri": string } ``` |
