---
title: "ModelMonitoringNotificationSpec"
original_title: "ModelMonitoringNotificationSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringNotificationSpec"
lastmod: "2026-06-09T17:56:36+00:00"
---

# ModelMonitoringNotificationSpec

模型監控統計資料／警示的通知規格（電子郵件、通知管道）。
欄位 `emailConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringNotificationSpec#EmailConfig`)`` 電子郵件警示設定。
`enableCloudLogging` `boolean` 將異常轉儲至 Cloud Logging。異常會放入以 proto \[google.cloud.aiplatform.logging.ModelMonitoringAnomaliesLogEntry\]\[\] 編碼的 json 承載。此資料可進一步匯入至 Pub/Sub 或 Cloud Logging 支援的任何其他服務。
`notificationChannelConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringNotificationSpec#NotificationChannelConfig`)`` 通知管道設定。

| JSON 表示法 |
|---|
| ``` { "emailConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringNotificationSpec#EmailConfig`) }, "enableCloudLogging": boolean, "notificationChannelConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringNotificationSpec#NotificationChannelConfig`) } ] } ``` |

## EmailConfig

電子郵件警示的設定。
欄位 `userEmails[]` `string` 要傳送警示的電子郵件地址。

| JSON 表示法 |
|---|
| ``` { "userEmails": [ string ] } ``` |

## NotificationChannelConfig

Google Cloud 通知管道設定。
欄位 `notificationChannel` `string` NotificationChannels 的資源名稱。格式必須為 `projects/<project_id_or_number>/notificationChannels/<channelId>`

| JSON 表示法 |
|---|
| ``` { "notificationChannel": string } ``` |
