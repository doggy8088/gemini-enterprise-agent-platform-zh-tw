---
title: "MultimodalDatasetMetadata"
original_title: "MultimodalDatasetMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MultimodalDatasetMetadata"
lastmod: "2026-09-01T18:06:28+00:00"
---

多模態資料集的中繼資料。
欄位 `inputConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MultimodalDatasetMetadata#MultimodalDatasetInputConfig`)`` 指定輸入來源與設定。
`geminiRequestReadConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiRequestReadConfig`)`` 從資料集讀取 Gemini 請求的設定。
`keyColumnName` `string` 包含各列鍵值的 BigQuery 資料表資料行名稱。

| JSON 表示法 |
|---|
| ``` { "inputConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MultimodalDatasetMetadata#MultimodalDatasetInputConfig`) }, "geminiRequestReadConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiRequestReadConfig`) }, "keyColumnName": string } ``` |

## MultimodalDatasetInputConfig

指定輸入來源與設定。
欄位 `source` `Union type` 輸入的來源。目前僅支援 BigQuery 做為來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `bigquerySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MultimodalDatasetMetadata#BigQuerySource`)`` BigQuery 來源資料表。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // source "bigquerySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MultimodalDatasetMetadata#BigQuerySource`) } // Union type } ``` |

## BigQuerySource

指定 BigQuery 來源。
欄位 `uri` `string` BigQuery 資料表的 URI。例如 <bq://project.bqDataset.bqTable>

| JSON 表示法 |
|---|
| ``` { "uri": string } ``` |
