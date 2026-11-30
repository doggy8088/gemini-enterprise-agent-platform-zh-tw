---
title: "REST 資源：projects.locations.featureGroups.featureMonitors.featureMonitorJobs"
original_title: "REST Resource: projects.locations.featureGroups.featureMonitors.featureMonitorJobs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs"
lastmod: "2026-06-09T17:57:20+00:00"
---

# REST 資源：projects.locations.featureGroups.featureMonitors.featureMonitorJobs

## 資源：FeatureMonitorJob

Agent Platform 特徵監控作業。
欄位 `name` `string` 識別碼。FeatureMonitorJob 的名稱。格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}/featureMonitors/{featureMonitor}/featureMonitorJobs/{featureMonitorJob}`.
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 FeatureMonitorJob 建立的時間戳記。建立 FeatureMonitorJob 表示該作業處於待處理狀態／正在等候足夠的資源，但可能尚未開始執行。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`finalStatus` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。FeatureMonitorJob 的最終狀態。
`jobSummary` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs#JobSummary`)`` 僅供輸出。來自 FeatureMonitorJob 的摘要。
`labels` `map (key: string, value: string)` 選填。含有使用者定義中繼資料的標籤，用於整理您的 FeatureMonitorJob。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

詳情與標籤範例請參閱 <https://goo.gl/xmQnxf>。最多可將 64 個使用者標籤與一個 FeatureMonitor 建立關聯（系統標籤除外）。」系統保留的標籤鍵字首為 "aiplatform.googleapis.com/"，且不可變更。
`description` `string` 選填。FeatureMonitor 的說明。
`driftBaseFeatureMonitorJobId` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。據以計算漂移的 FeatureMonitorJob ID。
`driftBaseSnapshotTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。據以計算漂移的資料快照時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`featureSelectionConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelectionConfig`)`` 僅供輸出。建立 FeatureMonitorJob 時使用的特徵選取設定。
`triggerType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs#FeatureMonitorJobTrigger`)`` 僅供輸出。特徵監控作業的觸發類型。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "finalStatus": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "jobSummary": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs#JobSummary`) }, "labels": { string: string, ... }, "description": string, "driftBaseFeatureMonitorJobId": string, "driftBaseSnapshotTime": string, "featureSelectionConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelectionConfig`) }, "triggerType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs#FeatureMonitorJobTrigger`) } ``` |

## JobSummary

來自 FeatureMonitorJob 的摘要。
欄位 `totalSlotMs` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。耗用的 BigQuery 運算單元毫秒數。
`featureStatsAndAnomalies[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAndAnomaly`)`` 僅供輸出。特徵及其統計資料與異常

| JSON 表示法 |
|---|
| ``` { "totalSlotMs": string, "featureStatsAndAnomalies": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAndAnomaly`) } ] } ``` |

## FeatureMonitorJobTrigger

觸發類型的選項。

| 列舉 ||
|---|---|
| `FEATURE_MONITOR_JOB_TRIGGER_UNSPECIFIED` | 未指定觸發類型。 |
| `FEATURE_MONITOR_JOB_TRIGGER_PERIODIC` | 由定期排程觸發。 |
| `FEATURE_MONITOR_JOB_TRIGGER_ON_DEMAND` | 由 featureMonitorJobs.create 請求依需求觸發。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/create` | 建立新的特徵監控作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/get` | 取得特徵監控作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/list` | 列出特徵監控作業。 |
