---
title: "方法：projects.locations.modelDeploymentMonitoringJobs.searchModelDeploymentMonitoringStatsAnomalies"
original_title: "Method: projects.locations.modelDeploymentMonitoringJobs.searchModelDeploymentMonitoringStatsAnomalies"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.modelDeploymentMonitoringJobs.searchModelDeploymentMonitoringStatsAnomalies

搜尋在指定時間範圍內產生的 Model Monitoring 統計資料。

### 端點

post `https://{service-endpoint}/v1/{modelDeploymentMonitoringJob}:searchModelDeploymentMonitoringStatsAnomalies`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`modelDeploymentMonitoringJob` `string` 必填。ModelDeploymentMonitoring Job 資源名稱。格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{modelDeploymentMonitoringJob}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `deployedModelId` `string` 必填。\[ModelDeploymentMonitoringObjectiveConfig.deployed_model_id\] 的 DeployedModel ID。
`featureDisplayName` `string` 特徵顯示名稱。若指定，僅傳回屬於此特徵的統計資料。格式：`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#FeatureHistoricStatsAnomalies.FIELDS.feature_display_name`，範例："user_destination"。
`objectives[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#StatsAnomaliesObjective`)`` 必填。要擷取的統計資料目標。
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 從先前的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#google.cloud.aiplatform.v1.JobService.SearchModelDeploymentMonitoringStatsAnomalies` 呼叫收到的分頁 token。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 產生中統計資料的最早時間戳記。若未設定，表示擷取統計資料至最早可能的統計資料。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 產生中統計資料的最晚時間戳記。若未設定，表示擷取統計資料至最晚可能的統計資料。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#google.cloud.aiplatform.v1.JobService.SearchModelDeploymentMonitoringStatsAnomalies` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `monitoringStats[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#ModelMonitoringStatsAnomalies`)`` 針對所要求的目標擷取的統計資料。回應中最多有 1000 個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#FeatureHistoricStatsAnomalies.FIELDS.prediction_stats`。
`nextPageToken` `string` 可供下一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#google.cloud.aiplatform.v1.JobService.SearchModelDeploymentMonitoringStatsAnomalies` 呼叫使用的分頁 token。

| JSON 表示法 |
|---|
| ``` { "monitoringStats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#ModelMonitoringStatsAnomalies`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `modelDeploymentMonitoringJob` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelDeploymentMonitoringJobs.searchStatsAnomalies`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## StatsAnomaliesObjective

針對特定目標要求的統計資料。
欄位 `type` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#ModelDeploymentMonitoringObjectiveType`)`` `topFeatureCount` `integer` 若已設定，則會擷取 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#body.request_body.FIELDS.start_time` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#body.request_body.FIELDS.end_time` 之間的所有特徵歸因分數，且在此情況下分頁 token 不會生效。僅用於擷取在最近一次監控執行中，特徵歸因分數最高的頂端特徵的特徵歸因分數。

| JSON 表示法 |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#ModelDeploymentMonitoringObjectiveType`), "topFeatureCount": integer } ``` |

## ModelDeploymentMonitoringObjectiveType

Model Monitoring 目標類型。

| 列舉 ||
|---|---|
| `MODEL_DEPLOYMENT_MONITORING_OBJECTIVE_TYPE_UNSPECIFIED` | 預設值，不應設定。 |
| `RAW_FEATURE_SKEW` | 原始特徵值的統計資料，用於偵測訓練與預測資料集之間的偏斜。 |
| `RAW_FEATURE_DRIFT` | 原始特徵值的統計資料，用於偵測服務與預測資料集之間的漂移。 |
| `FEATURE_ATTRIBUTION_SKEW` | 特徵歸因分數，用於偵測訓練與預測資料集之間的偏斜。 |
| `FEATURE_ATTRIBUTION_DRIFT` | 特徵歸因分數，用於偵測在不同時間範圍內收集的預測資料集之間的偏斜。 |

## ModelMonitoringStatsAnomalies

由 Model Monitoring 產生的統計資料與異常。
欄位 `objective` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#ModelDeploymentMonitoringObjectiveType`)`` 這些統計資料與異常所屬的 Model Monitoring 目標。
`deployedModelId` `string` 已部署模型的 ID。
`anomalyCount` `integer` 所有統計資料中的異常數量。
`featureStats[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#FeatureHistoricStatsAnomalies`)`` 針對所有特徵產生的歷史統計資料與異常清單。

| JSON 表示法 |
|---|
| ``` { "objective": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#ModelDeploymentMonitoringObjectiveType`), "deployedModelId": string, "anomalyCount": integer, "featureStats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies#FeatureHistoricStatsAnomalies`) } ] } ``` |

## FeatureHistoricStatsAnomalies

特定特徵的歷史統計資料（與異常）。
欄位 `featureDisplayName` `string` 特徵的顯示名稱。
`threshold` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs#ThresholdConfig`)`` 異常偵測的閾值。
`trainingStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.FeatureStatsAnomaly`)`` 針對訓練資料集計算的統計資料。
`predictionStats[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.FeatureStatsAnomaly`)`` 由不同時間範圍的預測資料集產生的歷史統計資料清單。

| JSON 表示法 |
|---|
| ``` { "featureDisplayName": string, "threshold": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs#ThresholdConfig`) }, "trainingStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.FeatureStatsAnomaly`) }, "predictionStats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features#Feature.FeatureStatsAnomaly`) } ] } ``` |
