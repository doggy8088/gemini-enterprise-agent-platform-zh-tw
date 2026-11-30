---
title: "ModelMonitoringAlertConfig"
original_title: "ModelMonitoringAlertConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringAlertConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

模型監控的警示設定。
欄位 `enableLogging` `boolean` 將異常轉儲至 Cloud Logging。異常會放入以 proto `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ModelMonitoringStatsAnomalies` 編碼的 json 承載。此資料可進一步同步至 Pub/Sub 或 Cloud Logging 支援的任何其他服務。
`notificationChannels[]` `string` 要傳送警示的 NotificationChannels 資源名稱。格式必須為 `projects/<project_id_or_number>/notificationChannels/<channelId>`
`alert` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`emailAlertConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringAlertConfig#EmailAlertConfig`)`` 電子郵件警示設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "enableLogging": boolean, "notificationChannels": [ string ], // alert "emailAlertConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringAlertConfig#EmailAlertConfig`) } // Union type } ``` |

## EmailAlertConfig

電子郵件警示的設定。
欄位 `userEmails[]` `string` 要傳送警示的電子郵件地址。

| JSON 表示法 |
|---|
| ``` { "userEmails": [ string ] } ``` |
