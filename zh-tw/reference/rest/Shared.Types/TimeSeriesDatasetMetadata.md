---
title: "TimeSeriesDatasetMetadata"
original_title: "TimeSeriesDatasetMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSeriesDatasetMetadata"
lastmod: "2026-09-01T18:06:28+00:00"
---

包含時間序列資料的 Dataset 的中繼資料。
欄位 `inputConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSeriesDatasetMetadata#InputConfig`)`` `timeSeriesIdentifierColumn` `string` 用來識別時間序列的時間序列識別碼資料行的資料行名稱。
`timeColumn` `string` 用來識別時間序列中時間順序的時間資料行的資料行名稱。

| JSON representation |
|---|
| ``` { "inputConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSeriesDatasetMetadata#InputConfig`) }, "timeSeriesIdentifierColumn": string, "timeColumn": string } ``` |

## InputConfig

時間序列 Dataset 的資料來源。Dataset 不會直接儲存資料，只會儲存指向其資料的指標。
欄位 `source` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSeriesDatasetMetadata#GcsSource`)`` `bigquerySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSeriesDatasetMetadata#BigQuerySource`)`` 互斥欄位結束。

| JSON representation |
|---|
| ``` { // source "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSeriesDatasetMetadata#GcsSource`) }, "bigquerySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSeriesDatasetMetadata#BigQuerySource`) } // Union type } ``` |

## GcsSource

欄位 `uri[]` `string` 一或多個檔案的 Cloud Storage URI。僅支援 CSV 檔案。CSV 檔案的第一行會用作標頭。如果有多個檔案，標頭為依字典順序排序後第一個檔案的第一行，其他檔案必須包含完全相同的標頭，或省略標頭。

| JSON representation |
|---|
| ``` { "uri": [ string ] } ``` |

## BigQuerySource

欄位 `uri` `string` BigQuery 資料表的 URI。

| JSON representation |
|---|
| ``` { "uri": string } ``` |
