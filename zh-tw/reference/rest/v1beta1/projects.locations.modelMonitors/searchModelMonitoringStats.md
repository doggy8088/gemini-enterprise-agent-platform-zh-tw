---
title: "方法：projects.locations.modelMonitors.searchModelMonitoringStats"
original_title: "Method: projects.locations.modelMonitors.searchModelMonitoringStats"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.modelMonitors.searchModelMonitoringStats

搜尋在指定時間範圍內產生的 Model Monitoring 統計資料。

### 端點

post `https://{service-endpoint}/v1beta1/{modelMonitor}:searchModelMonitoringStats`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`modelMonitor` `string` 必填。ModelMonitor 資源名稱。格式：`projects/{project}/locations/{location}/modelMonitors/{modelMonitor}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `statsFilter` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#SearchModelMonitoringStatsFilter`)`` 用於搜尋不同統計資料的篩選條件。
`timeInterval` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`)`` 應傳回結果的時間間隔。
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 從先前的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#google.cloud.aiplatform.v1beta1.ModelMonitoringService.SearchModelMonitoringStats` 呼叫收到的分頁 token。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#google.cloud.aiplatform.v1beta1.ModelMonitoringService.SearchModelMonitoringStats` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `monitoringStats[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#ModelMonitoringStats`)`` 針對所要求的目標擷取的統計資料。
`nextPageToken` `string` 可供下一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#google.cloud.aiplatform.v1beta1.ModelMonitoringService.SearchModelMonitoringStats` 呼叫使用的分頁 token。

| JSON 表示法 |
|---|
| ``` { "monitoringStats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#ModelMonitoringStats`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `modelMonitor` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelMonitors.searchModelMonitoringStats`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## SearchModelMonitoringStatsFilter

用於搜尋 ModelMonitoringStats 的篩選條件。
欄位 `filter` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`tabularStatsFilter` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#TabularStatsFilter`)`` 表格式統計資料篩選條件。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // filter "tabularStatsFilter": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#TabularStatsFilter`) } // Union type } ``` |

## TabularStatsFilter

表格式統計資料篩選條件。
欄位 `statsName` `string` 若未指定，將傳回所有 stats_names。
`objectiveType` `string` 支援的監控目標之一：`raw-feature-drift` `prediction-output-drift` `feature-attribution`
`modelMonitoringJob` `string` 來自特定監控工作。
`modelMonitoringSchedule` `string` 來自特定監控排程。
`algorithm` `string` 指定用於距離計算的演算法類型，例如：jensen_shannon_divergence、l_infinity。

| JSON 表示法 |
|---|
| ``` { "statsName": string, "objectiveType": string, "modelMonitoringJob": string, "modelMonitoringSchedule": string, "algorithm": string } ``` |

## ModelMonitoringStats

表示某個指標的統計資料集合。
欄位 `stats` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`tabularStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#ModelMonitoringTabularStats`)`` 產生的表格式統計資料。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // stats "tabularStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#ModelMonitoringTabularStats`) } // Union type } ``` |

## ModelMonitoringTabularStats

描述表格式指標隨時間變化之值的資料點集合。
欄位 `statsName` `string` 統計資料名稱。
`objectiveType` `string` 支援的監控目標之一：`raw-feature-drift` `prediction-output-drift` `feature-attribution`
`dataPoints[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#ModelMonitoringStatsDataPoint`)`` 此時間序列的資料點。列出時間序列時，資料點會以時間倒序傳回。

| JSON 表示法 |
|---|
| ``` { "statsName": string, "objectiveType": string, "dataPoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#ModelMonitoringStatsDataPoint`) } ] } ``` |

## ModelMonitoringStatsDataPoint

表示單一統計資料點。
欄位 `currentStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#TypedValue`)`` 來自目前資料集的統計資料。
`baselineStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#TypedValue`)`` 來自基準資料集的統計資料。
`thresholdValue` `number` 閾值。
`hasAnomaly` `boolean` 表示統計資料是否有異常。
`modelMonitoringJob` `string` 模型監控工作資源名稱。
`schedule` `string` 排程資源名稱。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 統計資料建立時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`algorithm` `string` 用於計算指標的演算法，例如：jensen_shannon_divergence、l_infinity。

| JSON 表示法 |
|---|
| ``` { "currentStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#TypedValue`) }, "baselineStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#TypedValue`) }, "thresholdValue": number, "hasAnomaly": boolean, "modelMonitoringJob": string, "schedule": string, "createTime": string, "algorithm": string } ``` |

## TypedValue

統計資料的型別值。
欄位 `value` `Union type` 型別值。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`doubleValue` `number` Double。
`distributionValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#DistributionDataValue`)`` 分布。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // value "doubleValue": number, "distributionValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats#DistributionDataValue`) } // Union type } ``` |

## DistributionDataValue

一組值的摘要統計資料。
欄位 `distribution` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 採用 `tensorflow.metadata.v0.DatasetFeatureStatistics` 格式的預測監控漂移分布。
`distributionDeviation` `number` 目前資料集統計資料與基準資料集統計資料之間的分布距離偏差。\* 對於類別型特徵，分布距離以 L-無限範數或 Jensen--Shannon 散度計算。\* 對於數值型特徵，分布距離以 Jensen--Shannon 散度計算。

| JSON 表示法 |
|---|
| ``` { "distribution": value, "distributionDeviation": number } ``` |
