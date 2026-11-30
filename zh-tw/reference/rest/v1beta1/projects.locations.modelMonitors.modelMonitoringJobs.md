---
title: "資源：ModelMonitoringJob"
original_title: "Resource: ModelMonitoringJob"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：ModelMonitoringJob

代表使用不同監控演算法分析資料集的模型監控作業。
欄位 `name` `string` 僅供輸出。ModelMonitoringJob 的資源名稱。格式：`projects/{projectId}/locations/{locationId}/modelMonitors/{modelMonitorId}/modelMonitoringJobs/{modelMonitoringJobId}`
`displayName` `string` ModelMonitoringJob 的顯示名稱。名稱最長可達 128 個字元，可由任意 UTF-8 字元組成。
`modelMonitoringSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob.ModelMonitoringSpec`)`` 模型監控作業規格。概述監控目標、通知與結果匯出的規格。若留空，將套用頂層資源「ModelMonitor」的預設監控規格。若有提供，我們將使用此處定義的規格，而非預設規格。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ModelMonitoringJob 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ModelMonitoringJob 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/JobState`)`` 僅供輸出。監控作業的狀態。\* 當作業仍在建立中，狀態會是「JOB_STATE_PENDING」。\* 一旦作業建立成功，狀態會是「JOB_STATE_RUNNING」。\* 一旦作業完成，狀態會是「JOB_STATE_FAILED」、「JOB_STATE_SUCCEEDED」、「JOB_STATE_PARTIALLY_SUCCEEDED」其中之一。
`schedule` `string` 僅供輸出。排程資源名稱。僅在作業由排程觸發時才會出現。
`jobExecutionDetail` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob.ModelMonitoringJobExecutionDetail`)`` 僅供輸出。所有監控目標的執行結果。
`scheduleTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ModelMonitoringJob 排定的時間戳記。僅在作業由排程觸發時才會出現。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "modelMonitoringSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob.ModelMonitoringSpec`) }, "createTime": string, "updateTime": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/JobState`), "schedule": string, "jobExecutionDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob.ModelMonitoringJobExecutionDetail`) }, "scheduleTime": string } ``` |

### ModelMonitoringSpec

模型監控作業規格。概述監控目標、通知與結果匯出的規格。
欄位 `objectiveSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob.ModelMonitoringObjectiveSpec`)`` 監控目標規格。
`notificationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringNotificationSpec`)`` 模型監控通知規格。
`outputSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringOutputSpec`)`` 指標、錯誤記錄等項目的輸出目的地規格。

| JSON 表示法 |
|---|
| ``` { "objectiveSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob.ModelMonitoringObjectiveSpec`) }, "notificationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringNotificationSpec`) }, "outputSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringOutputSpec`) } } ``` |

### ModelMonitoringObjectiveSpec

監控目標規格。
欄位 `explanationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec`)`` 解說規格。當目標規格包含特徵歸因目標時，必須提供此規格。
`baselineDataset` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput`)`` 基準資料集。可以是訓練資料集，或前一期的正式環境服務資料集。
`targetDataset` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput`)`` 目標資料集。
`objective` `Union type` 監控目標。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`tabularObjective` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective`)`` 表格式監控目標。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "explanationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec`) }, "baselineDataset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput`) }, "targetDataset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput`) }, // objective "tabularObjective": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective`) } // Union type } ``` |

### ModelMonitoringJobExecutionDetail

代表作業的執行詳細資料。
欄位 `baselineDatasets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob.ProcessedDataset`)`` 已處理的基準資料集。
`targetDatasets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob.ProcessedDataset`)`` 已處理的目標資料集。
`objectiveStatus` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`))`` 每個監控目標的資料處理狀態。索引鍵為目標。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 其他作業錯誤狀態。

| JSON 表示法 |
|---|
| ``` { "baselineDatasets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob.ProcessedDataset`) } ], "targetDatasets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob.ProcessedDataset`) } ], "objectiveStatus": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, ... }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } } ``` |

### ProcessedDataset

已處理的資料集資訊。
欄位 `location` `string` 已處理資料集的實際資料位置。
`timeRange` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`)`` 資料集時間範圍資訊（若有）。

| JSON 表示法 |
|---|
| ``` { "location": string, "timeRange": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`) } } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs/create` | 建立 ModelMonitoringJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs/delete` | 刪除 ModelMonitoringJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs/get` | 取得 ModelMonitoringJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs/list` | 列出 ModelMonitoringJob。 |
