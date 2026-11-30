---
title: "方法：projects.locations.modelMonitors.searchModelMonitoringAlerts"
original_title: "Method: projects.locations.modelMonitors.searchModelMonitoringAlerts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.modelMonitors.searchModelMonitoringAlerts

傳回 Model Monitoring 警示。

### 端點

post `https://{service-endpoint}/v1beta1/{modelMonitor}:searchModelMonitoringAlerts`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`modelMonitor` `string` 必填。ModelMonitor 資源名稱。格式：`projects/{project}/locations/{location}/modelMonitors/{modelMonitor}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `modelMonitoringJob` `string` 若非為空，傳回此模型監控工作的警示。
`alertTimeInterval` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`)`` 若非為空，傳回此時間間隔內的警示。
`statsName` `string` 若非為空，傳回此 statsName 的警示。
`objectiveType` `string` 若非為空，傳回此目標類型的警示。支援的監控目標：`raw-feature-drift` `prediction-output-drift` `feature-attribution`
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 從先前的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts#google.cloud.aiplatform.v1beta1.ModelMonitoringService.SearchModelMonitoringAlerts` 呼叫收到的分頁 token。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts#google.cloud.aiplatform.v1beta1.ModelMonitoringService.SearchModelMonitoringAlerts` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `modelMonitoringAlerts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts#ModelMonitoringAlert`)`` 針對所要求的目標擷取的警示。依警示時間遞減排序。
`totalNumberAlerts` `string (https://developers.google.com/discovery/v1/type-format format)` 依所要求的目標擷取的警示總數。
`nextPageToken` `string` 可供下一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts#google.cloud.aiplatform.v1beta1.ModelMonitoringService.SearchModelMonitoringAlerts` 呼叫使用的分頁 token。

| JSON 表示法 |
|---|
| ``` { "modelMonitoringAlerts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts#ModelMonitoringAlert`) } ], "totalNumberAlerts": string, "nextPageToken": string } ``` |

### IAM 權限

在 `modelMonitor` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelMonitors.searchModelMonitoringAlerts`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ModelMonitoringAlert

表示單一監控警示。目前用於 modelMonitors.searchModelMonitoringAlerts API，因此此訊息包裝的警示屬於請求中要求的資源。
欄位 `statsName` `string` 統計資料名稱。
`objectiveType` `string` 支援的監控目標之一：`raw-feature-drift` `prediction-output-drift` `feature-attribution`
`alertTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 警示建立時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`anomaly` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts#ModelMonitoringAnomaly`)`` 異常詳細資料。

| JSON 表示法 |
|---|
| ``` { "statsName": string, "objectiveType": string, "alertTime": string, "anomaly": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts#ModelMonitoringAnomaly`) } } ``` |

## ModelMonitoringAnomaly

表示單一模型監控異常。
欄位 `modelMonitoringJob` `string` 模型監控工作資源名稱。
`algorithm` `string` 用於計算指標的演算法，例如：jensen_shannon_divergence、l_infinity。
`anomaly` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`tabularAnomaly` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts#TabularAnomaly`)`` 表格式異常。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "modelMonitoringJob": string, "algorithm": string, // anomaly "tabularAnomaly": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts#TabularAnomaly`) } // Union type } ``` |

## TabularAnomaly

表格式異常詳細資料。
欄位 `anomalyUri` `string` 其他異常資訊。例如 Google Cloud Storage URI。
`summary` `string` 此異常的概覽。
`anomaly` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 異常主體。
`triggerTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 觸發異常的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`condition` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`)`` 與此異常相關聯的警示條件。

| JSON 表示法 |
|---|
| ``` { "anomalyUri": string, "summary": string, "anomaly": value, "triggerTime": string, "condition": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`) } } ``` |
