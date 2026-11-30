---
title: "BigQueryDestination"
original_title: "BigQueryDestination"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination"
lastmod: "2026-06-09T17:57:02+00:00"
---

# BigQueryDestination

輸出內容的 BigQuery 位置。
欄位 `outputUri` `string` 必填。指向專案或資料表的 BigQuery URI，最多 2000 個字元。

僅指定專案時，系統會建立 Dataset 和 Table。指定完整資料表參照時，Dataset 必須存在，且資料表不得存在。

可接受的格式：

- BigQuery 路徑。例如：`bq://projectId` 或 `bq://projectId.bqDatasetId` 或 `bq://projectId.bqDatasetId.bqTableId`。

| JSON 表示法 |
|---|
| ``` { "outputUri": string } ``` |