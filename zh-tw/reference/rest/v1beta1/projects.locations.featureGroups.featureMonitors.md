---
title: "REST 資源：projects.locations.featureGroups.featureMonitors"
original_title: "REST Resource: projects.locations.featureGroups.featureMonitors"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors"
lastmod: "2026-06-09T17:57:25+00:00"
---

# REST 資源：projects.locations.featureGroups.featureMonitors

## 資源：FeatureMonitor

Agent Platform 特徵監控器。
欄位 `name` `string` 識別碼。FeatureMonitor 的名稱。格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}/featureMonitors/{featureMonitor}`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 FeatureMonitor 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 FeatureMonitor 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`etag` `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。
`labels` `map (key: string, value: string)` 選填。含有使用者定義中繼資料的標籤，用於整理您的 FeatureMonitor。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

詳情與標籤範例請參閱 <https://goo.gl/xmQnxf>。最多可將 64 個使用者標籤與一個 FeatureMonitor 建立關聯（系統標籤除外）。" 系統保留的標籤鍵字首為 "aiplatform.googleapis.com/"，且不可變更。
`description` `string` 選填。FeatureMonitor 的說明。
`scheduleConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors#ScheduleConfig`)`` 必填。FeatureMonitor 的排程設定。
`featureSelectionConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelectionConfig`)`` 必填。FeatureMonitor 的特徵選取設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "etag": string, "labels": { string: string, ... }, "description": string, "scheduleConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors#ScheduleConfig`) }, "featureSelectionConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelectionConfig`) } } ``` |

## ScheduleConfig

FeatureMonitor 的排程設定。
欄位 `cron` `string` 用於啟動排程執行的 Cron 排程（<https://en.wikipedia.org/wiki/Cron>）。若要為 cron 工作表明確設定時區，請在 cron 工作表加上前置字元："CRON_TZ=${IANA_TIME_ZONE}" 或 "TZ=${IANA_TIME_ZONE}"。${IANA_TIME_ZONE} 只能是 IANA 時區資料庫中的有效字串。例如："CRON_TZ=America/New_York 1 \* \* \* \*" 或 "TZ=America/New_York 1 \* \* \* \*"。

| JSON 表示法 |
|---|
| ``` { "cron": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/create` | 在指定的專案、位置與 FeatureGroup 中建立新的 FeatureMonitor。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/delete` | 刪除單一 FeatureMonitor。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/get` | 取得單一 FeatureMonitor 的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/list` | 列出指定專案與位置中的 FeatureGroup。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/patch` | 更新單一 FeatureMonitor 的參數。 |