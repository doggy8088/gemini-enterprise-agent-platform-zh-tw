---
title: "資源：Schedule"
original_title: "Resource: Schedule"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：Schedule

Schedule 的執行個體會根據使用者指定的時間規格與 API 請求類型，定期排程執行作業以發出 API 呼叫。
欄位 `name` `string` 不可變更。Schedule 的資源名稱。
`displayName` `string` 必填。使用者提供的 Schedule 名稱。名稱長度最多可達 128 個字元，可由任何 UTF-8 字元組成。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。可排程首次執行的時間戳記。未指定時，預設為 Schedule 的建立時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。此時間戳記之後便無法排程新的執行作業。若有指定，Schedule 將在到達 endTime 或 scheduled_run_count \>= maxRunCount 時完成。若未指定，新的執行作業將持續排程，直到此 Schedule 暫停或刪除為止。已排程的執行作業將可完成。若未指定，則不設定。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`maxRunCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。排程的執行作業次數上限。若有指定，Schedule 將在 startedRunCount \>= maxRunCount 或到達 endTime 時完成。若未指定，新的執行作業將持續排程，直到此 Schedule 暫停或刪除為止。已排程的執行作業將可完成。若未指定，則不設定。
`startedRunCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此排程已開始的執行作業數量。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#State`)`` 僅供輸出。此 Schedule 的狀態。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。建立此 Schedule 的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。更新此 Schedule 的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`nextRunTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 應排程下一次執行的時間戳記。nextRunTime 位於過去表示執行作業的開始時間落後於排程。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`lastPauseTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 上次暫停的時間戳記。若從未暫停，則不設定。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`lastResumeTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 上次從暫停恢復的時間戳記。若從未從暫停恢復，則不設定。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`maxConcurrentRunCount` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。此 Schedule 可同時開始的執行作業數量上限。這是啟動排程請求的上限，而非請求所建立的作業／工作執行數量的上限（若適用）。
`maxConcurrentActiveRunCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。指定此 Schedule 可同時執行的有效執行作業數量上限。這會限制可同時處於非終端狀態的執行作業數量。目前，此欄位僅支援 CreatePipelineJobRequest 類型的請求。
`allowQueueing` `boolean` 選填。達到 max_concurrent_runs 上限時，是否可將新的排程執行作業排入佇列。若設為 true，新的執行作業將排入佇列而非略過。預設為 false。
`catchUp` `boolean` 僅供輸出。從 PAUSED 狀態恢復排程時，是否補排錯過的執行作業。若設為 true，所有錯過的執行作業都將排程。新的執行作業將在補排完成後排程。預設為 false。
`lastScheduledRunResponse` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#RunResponse`)`` 僅供輸出。上次排程執行的回應。這是啟動排程請求的回應，而非請求所建立的作業／工作執行的回應（若適用）。若尚未排程任何執行作業，則不設定。
`time_specification` `Union type` 必填。用於啟動排程執行的時間規格。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `cron` `string` 用於啟動排程執行的 Cron 排程（<https://en.wikipedia.org/wiki/Cron>）。若要明確為 cron 排程設定時區，請在 cron 排程中加上前置詞："CRON_TZ=${IANA_TIME_ZONE}" 或 "TZ=${IANA_TIME_ZONE}"。${IANA_TIME_ZONE} 僅可為 IANA 時區資料庫中的有效字串。例如："CRON_TZ=America/New_York 1 \* \* \* \*" 或 "TZ=America/New_York 1 \* \* \* \*"。
互斥欄位清單結束。 `request` `Union type` 必填。用於啟動排程執行的 API 請求範本。請求範本不支援使用者指定的 ID。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `createPipelineJobRequest` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#CreatePipelineJobRequest`)`` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/create#google.cloud.aiplatform.v1beta1.PipelineService.CreatePipelineJob` 的請求。CreatePipelineJobRequest.parent 欄位為必填（格式：projects/{project}/locations/{location}）。
`createModelMonitoringJobRequest` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#CreateModelMonitoringJobRequest`)`` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs/create#google.cloud.aiplatform.v1beta1.ModelMonitoringService.CreateModelMonitoringJob` 的請求。
`createNotebookExecutionJobRequest` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#CreateNotebookExecutionJobRequest`)`` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs/create#google.cloud.aiplatform.v1beta1.NotebookService.CreateNotebookExecutionJob` 的請求。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "startTime": string, "endTime": string, "maxRunCount": string, "startedRunCount": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#State`), "createTime": string, "updateTime": string, "nextRunTime": string, "lastPauseTime": string, "lastResumeTime": string, "maxConcurrentRunCount": string, "maxConcurrentActiveRunCount": string, "allowQueueing": boolean, "catchUp": boolean, "lastScheduledRunResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#RunResponse`) }, // time_specification "cron": string // Union type // request "createPipelineJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#CreatePipelineJobRequest`) }, "createModelMonitoringJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#CreateModelMonitoringJobRequest`) }, "createNotebookExecutionJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#CreateNotebookExecutionJobRequest`) } // Union type } ``` |

## CreatePipelineJobRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/create#google.cloud.aiplatform.v1beta1.PipelineService.CreatePipelineJob` 的請求訊息。
欄位 `parent` `string` 必填。要在其中建立 PipelineJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`
`pipelineJob` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob`)`` 必填。要建立的 PipelineJob。
`pipelineJobId` `string` 要用於 PipelineJob 的 ID，將成為 PipelineJob 名稱的最後一個組成部分。若未提供，將自動產生 ID。

這個值應少於 128 個字元，有效字元為 `/[a-z][0-9]-/`。

| JSON 表示法 |
|---|
| ``` { "parent": string, "pipelineJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob`) }, "pipelineJobId": string } ``` |

## CreateModelMonitoringJobRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs/create#google.cloud.aiplatform.v1beta1.ModelMonitoringService.CreateModelMonitoringJob` 的請求訊息。
欄位 `parent` `string` 必填。ModelMonitoringJob 的父項。格式：`projects/{project}/locations/{location}/modelMoniitors/{modelMonitor}`
`modelMonitoringJob` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob`)`` 必填。要建立的 ModelMonitoringJob
`modelMonitoringJobId` `string` 選填。要用於 Model Monitoring Job 的 ID，將成為模型監控工作資源名稱的最後一個組成部分。

長度上限為 63 個字元，有效字元為 `/^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$/`。

| JSON 表示法 |
|---|
| ``` { "parent": string, "modelMonitoringJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob`) }, "modelMonitoringJobId": string } ``` |

## CreateNotebookExecutionJobRequest

\[NotebookService.CreateNotebookExecutionJob\] 的請求訊息。
欄位 `parent` `string` 必填。要在其中建立 NotebookExecutionJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`
`notebookExecutionJob` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs#NotebookExecutionJob`)`` 必填。要建立的 NotebookExecutionJob。
`notebookExecutionJobId` `string` 選填。使用者為 NotebookExecutionJob 指定的 ID。

| JSON 表示法 |
|---|
| ``` { "parent": string, "notebookExecutionJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs#NotebookExecutionJob`) }, "notebookExecutionJobId": string } ``` |

## State

排程可能處於的狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定。 |
| `ACTIVE` | Schedule 為啟用狀態。執行作業會依使用者指定的時間規格進行排程。 |
| `PAUSED` | 排程已暫停。在排程恢復前不會建立新的執行作業。已開始的執行作業將可完成。 |
| `COMPLETED` | Schedule 已完成。不會再排程新的執行作業。已開始的執行作業將可完成。處於完成狀態的 Schedule 無法暫停或恢復。 |

## RunResponse

排程執行的狀態。
欄位 `scheduledRunTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 根據使用者指定的排程所定的排程執行時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`runResponse` `string` 排程執行的回應。

| JSON 表示法 |
|---|
| ``` { "scheduledRunTime": string, "runResponse": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/create` | 建立 Schedule。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/delete` | 刪除 Schedule。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/get` | 取得 Schedule。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/list` | 列出 Location 中的 Schedule。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/patch` | 更新啟用或暫停中的 Schedule。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/pause` | 暫停 Schedule。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/resume` | 恢復已暫停的 Schedule 以開始排程新的執行作業。 |