---
title: "TablesDatasetMetadata"
original_title: "TablesDatasetMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TablesDatasetMetadata"
lastmod: "2026-09-01T18:06:28+00:00"
---

包含表格資料的 Dataset 的中繼資料。
欄位 `inputConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TablesDatasetMetadata#InputConfig`)``

| JSON 表示法 |
|---|
| ``` { "inputConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TablesDatasetMetadata#InputConfig`) } } ``` |

## InputConfig

表格 Dataset 的資料來源。Dataset 不會直接儲存資料，只會儲存指向其資料的指標。
欄位 `source` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TablesDatasetMetadata#GcsSource`)`` `bigquerySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TablesDatasetMetadata#BigQuerySource`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // source "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TablesDatasetMetadata#GcsSource`) }, "bigquerySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TablesDatasetMetadata#BigQuerySource`) } // Union type } ``` |

## GcsSource

欄位 `uri[]` `string` 一或多個檔案的 Cloud Storage URI。僅支援 CSV 檔案。CSV 檔案的第一行用作標頭。如果有多個檔案，標頭為按字典順序排列的第一個檔案的第一行，其他檔案必須包含完全相同的標頭，或省略標頭。

| JSON 表示法 |
|---|
| ``` { "uri": [ string ] } ``` |

## BigQuerySource

欄位 `uri` `string` BigQuery 資料表的 URI。例如 <bq://projectId.bqDatasetId.bqTableId>

| JSON 表示法 |
|---|
| ``` { "uri": string } ``` |