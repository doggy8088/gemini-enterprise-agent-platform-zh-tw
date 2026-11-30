---
title: "ModelMonitoringObjectiveConfig"
original_title: "ModelMonitoringObjectiveConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

模型監控的目標設定，包含偵測特定模型異常所需的資訊。
欄位 `trainingDataset` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#TrainingDataset`)`` 模型的訓練資料集。僅在指定 TrainingPredictionSkewDetectionConfig 時才須設定此欄位。
`trainingPredictionSkewDetectionConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#TrainingPredictionSkewDetectionConfig`)`` 訓練資料與預測資料之間偏斜的設定。
`predictionDriftDetectionConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#PredictionDriftDetectionConfig`)`` 預測資料漂移的設定。
`explanationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#ExplanationConfig`)`` 與 Vertex Explainable AI 整合的設定。

| JSON 表示法 |
|---|
| ``` { "trainingDataset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#TrainingDataset`) }, "trainingPredictionSkewDetectionConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#TrainingPredictionSkewDetectionConfig`) }, "predictionDriftDetectionConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#PredictionDriftDetectionConfig`) }, "explanationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#ExplanationConfig`) } } ``` |

## TrainingDataset

訓練資料集資訊。
欄位 `dataFormat` `string` 資料集的資料格式，僅適用於輸入來自 Google Cloud Storage 的情況。可能的格式如下：

"tf-record" 來源檔案為 TFRecord 檔案。

"csv" 來源檔案為 CSV 檔案。"jsonl" 來源檔案為 JSONL 檔案。
`targetField` `string` 模型要預測的目標欄位名稱。對訓練資料執行 Predict 和（或）Explain 時，將排除此欄位。
`loggingSamplingStrategy` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SamplingStrategy`)`` 從訓練資料集取樣資料的策略。若未設定，我們會處理整個資料集。
`data_source` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `dataset` `string` 用於訓練此模型的資料集資源名稱。
`gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`)`` 用於訓練此模型的非代管資料集的 Google Cloud Storage URI。
`bigquerySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource`)`` 用於訓練此模型的非代管資料集的 BigQuery 資料表。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "dataFormat": string, "targetField": string, "loggingSamplingStrategy": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SamplingStrategy`) }, // data_source "dataset": string, "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`) }, "bigquerySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource`) } // Union type } ``` |

## TrainingPredictionSkewDetectionConfig

訓練 \& 預測資料偏斜偵測的設定。其中指定了訓練資料集來源與偏斜偵測參數。
欄位 `skewThresholds` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`))`` 鍵為特徵名稱，值為閾值。若需監控某個特徵的偏斜，必須為該特徵設定值閾值。此處的閾值是針對訓練特徵與預測特徵之間的特徵分布距離。
`attributionScoreSkewThresholds` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`))`` 鍵為特徵名稱，值為閾值。此處的閾值是針對訓練特徵與預測特徵之間的歸因分數距離。
`defaultSkewThreshold` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`)`` 所有特徵共用的偏斜異常偵測閾值。未設定個別特徵閾值時，可使用此欄位為所有特徵指定閾值。

| JSON 表示法 |
|---|
| ``` { "skewThresholds": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`) }, ... }, "attributionScoreSkewThresholds": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`) }, ... }, "defaultSkewThreshold": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`) } } ``` |

## PredictionDriftDetectionConfig

預測資料漂移偵測的設定。
欄位 `driftThresholds` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`))`` 鍵為特徵名稱，值為閾值。若需監控某個特徵的漂移，必須為該特徵設定值閾值。此處的閾值是針對不同時間視窗之間的特徵分布距離。
`attributionScoreDriftThresholds` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`))`` 鍵為特徵名稱，值為閾值。此處的閾值是針對不同時間視窗之間的歸因分數距離。
`defaultDriftThreshold` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`)`` 所有特徵共用的漂移異常偵測閾值。未設定個別特徵閾值時，可使用此欄位為所有特徵指定閾值。

| JSON 表示法 |
|---|
| ``` { "driftThresholds": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`) }, ... }, "attributionScoreDriftThresholds": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`) }, ... }, "defaultDriftThreshold": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`) } } ``` |

## ExplanationConfig

與 Vertex Explainable AI 整合的設定。 僅適用於模型已填入 explanationSpec 的情況。
欄位 `enableFeatureAttributes` `boolean` 是否要分析 Vertex Explainable AI 特徵屬性分數。若設為 true，Agent Platform 會記錄說明回應中的特徵歸因，並對其進行偏斜／漂移偵測。
`explanationBaseline` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#ExplanationBaseline`)`` 使用基準資料集的 BatchPredictionJob 所產生的預測。

| JSON 表示法 |
|---|
| ``` { "enableFeatureAttributes": boolean, "explanationBaseline": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#ExplanationBaseline`) } } ``` |

## ExplanationBaseline

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob`針對模型監控基準資料集的輸出，可用於產生基準歸因分數。
欄位 `predictionFormat` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#PredictionFormat`)`` BatchPrediction 工作所產生預測的儲存格式。
`destination` `Union type` 指定 BatchExplain 工作輸出的設定。可用於產生特徵歸因分數的基準。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `gcs` ``object (`GcsDestination`)`` BatchExplain 輸出的 Cloud Storage 位置。
`bigquery` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination`)`` BatchExplain 輸出的 BigQuery 位置。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "predictionFormat": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig#PredictionFormat`), // destination "gcs": { object (`GcsDestination`) }, "bigquery": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination`) } // Union type } ``` |

## PredictionFormat

BatchPrediction 工作所產生預測的儲存格式。

| 列舉 ||
|---|---|
| `PREDICTION_FORMAT_UNSPECIFIED` | 不應設定。|
| `JSONL` | 預測結果位於 JSONL 檔案中。|
| `BIGQUERY` | 預測結果位於 BigQuery 中。|