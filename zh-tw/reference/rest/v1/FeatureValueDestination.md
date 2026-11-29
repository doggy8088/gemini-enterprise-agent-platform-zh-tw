---
title: "FeatureValueDestination"
original_title: "FeatureValueDestination"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/FeatureValueDestination"
lastmod: "2026-09-01T18:06:28+00:00"
---

特徵值與格式的目的地位置。
欄位 `destination` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `bigqueryDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/BigQueryDestination`)`` 以 BigQuery 格式輸出。 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/BigQueryDestination#FIELDS.output_uri`（位於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/FeatureValueDestination#FIELDS.bigquery_destination` 中）必須參照資料表。
`tfrecordDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/FeatureValueDestination#TFRecordDestination`)`` 以 TFRecord 格式輸出。

以下為 Featurestore 中的特徵值類型對應至 TFRecord 中特徵值類型的對照表：

    value type in Featurestore                 | value type in TFRecord
    DOUBLE, DOUBLE_ARRAY                       | FLOAT_LIST
    INT64, INT64_ARRAY                         | INT64_LIST
    STRING, STRING_ARRAY, BYTES                | BYTES_LIST
    true -> byte_string("true"), false -> byte_string("false")
    BOOL, BOOL_ARRAY (true, false)             | BYTES_LIST

`csvDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/FeatureValueDestination#CsvDestination`)`` 以 CSV 格式輸出。陣列特徵值類型不允許用於 CSV 格式。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // destination "bigqueryDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/BigQueryDestination`) }, "tfrecordDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/FeatureValueDestination#TFRecordDestination`) }, "csvDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/FeatureValueDestination#CsvDestination`) } // Union type } ``` |

## TFRecordDestination

TFRecord 輸出內容的儲存詳細資訊。
欄位 `gcsDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`)`` 必填。Google Cloud Storage 位置。

| JSON 表示法 |
|---|
| ``` { "gcsDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`) } } ``` |

## CsvDestination

CSV 輸出內容的儲存詳細資訊。
欄位 `gcsDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`)`` 必填。Google Cloud Storage 位置。

| JSON 表示法 |
|---|
| ``` { "gcsDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`) } } ``` |