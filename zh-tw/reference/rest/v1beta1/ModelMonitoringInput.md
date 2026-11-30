---
title: "ModelMonitoringInput"
original_title: "ModelMonitoringInput"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput"
lastmod: "2026-09-01T18:06:28+00:00"
---

模型監控資料輸入規格。
欄位 `dataset` `Union type` 資料集來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`columnizedDataset` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#ModelMonitoringDataset`)`` 欄位化資料集。
`batchPredictionOutput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#BatchPredictionOutput`)`` Agent Platform 批次預測工作。
`vertexEndpointLogs` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#VertexEndpointLogs`)`` Agent Platform 端點請求 \& 回應記錄。
互斥欄位清單結束。`time_spec` `Union type` 資料集的時間規格。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`timeInterval` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`)`` 要回傳結果的時間區間（startTime 與 endTime 的配對）。
`timeOffset` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#TimeOffset`)`` 要回傳結果的時間偏移設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // dataset "columnizedDataset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#ModelMonitoringDataset`) }, "batchPredictionOutput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#BatchPredictionOutput`) }, "vertexEndpointLogs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#VertexEndpointLogs`) } // Union type // time_spec "timeInterval": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`) }, "timeOffset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#TimeOffset`) } // Union type } ``` |

## ModelMonitoringDataset

輸入資料集規格。
欄位 `timestampField` `string` 時間戳記欄位。通常用於服務資料。
`data_location` `Union type` 為欄位化資料集選擇其中一個支援的資料位置。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`vertexDataset` `string` Agent Platform 代管資料集的資源名稱。
`gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#ModelMonitoringGcsSource`)`` Google Cloud Storage 資料來源。
`bigquerySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#ModelMonitoringBigQuerySource`)`` BigQuery 資料來源。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "timestampField": string, // data_location "vertexDataset": string, "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#ModelMonitoringGcsSource`) }, "bigquerySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#ModelMonitoringBigQuerySource`) } // Union type } ``` |

## ModelMonitoringGcsSource

Google Cloud Storage 中資料的資料集規格。
欄位 `gcsUri` `string` Google Cloud Storage URI，指向輸入檔案，可包含萬用字元。如需進一步瞭解萬用字元，請參閱 <https://cloud.google.com/storage/docs/wildcards>。
`format` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#DataFormat`)`` 資料集的資料格式。

| JSON 表示法 |
|---|
| ``` { "gcsUri": string, "format": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput#DataFormat`) } ``` |

## DataFormat

支援的資料格式。

| 列舉 ||
|---|---|
| `DATA_FORMAT_UNSPECIFIED` | 未指定資料格式，於未設定此欄位時使用。 |
| `CSV` | CSV 檔案。 |
| `TF_RECORD` | TfRecord 檔案 |
| `JSONL` | JsonL 檔案。 |

## ModelMonitoringBigQuerySource

BigQuery 中資料的資料集規格。
欄位 `connection` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`tableUri` `string` BigQuery URI，指向資料表，最多 2000 個字元。資料表中的所有資料欄都會被選取。可接受的形式：

- BigQuery 路徑。例如：`bq://projectId.bqDatasetId.bqTableId`。
`query` `string` 要使用的標準 SQL，以取代 `tableUri`。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // connection "tableUri": string, "query": string // Union type } ``` |

## BatchPredictionOutput

來自 Agent Platform 批次預測工作輸出的資料。
欄位 `batchPredictionJob` `string` Agent Platform 批次預測工作資源名稱。此工作必須與 \[ModelMonitor\].\[modelMonitoringTarget\] 中指定的模型版本相符。

| JSON 表示法 |
|---|
| ``` { "batchPredictionJob": string } ``` |

## VertexEndpointLogs

來自 Agent Platform 端點請求回應記錄的資料。
欄位 `endpoints[]` `string` 端點資源名稱清單。這些端點必須使用 \[Endpoint\].\[requestResponseLoggingConfig\] 啟用記錄，且必須包含與 \[ModelMonitor\].\[modelMonitoringTarget\] 中指定的模型版本對應的已部署模型。

| JSON 表示法 |
|---|
| ``` { "endpoints": [ string ] } ``` |

## TimeOffset

時間偏移設定。
欄位 `offset` `string` \[offset\] 是與截止時間的時間差。對於排程工作，截止時間為排程時間。對於非排程工作，截止時間為工作建立的時間。目前支援下列格式：'w\|W'：週，'d\|D'：日，'h\|H'：小時。例如：'1h' 代表 1 小時，'2d' 代表 2 天。
`window` `string` \[window\] 是指為分析所選取的資料範圍。您可以指定要檢查的資料量。目前支援下列格式：'w\|W'：週，'d\|D'：日，'h\|H'：小時。例如：'1h' 代表 1 小時，'2d' 代表 2 天。

| JSON 表示法 |
|---|
| ``` { "offset": string, "window": string } ``` |
