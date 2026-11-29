---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_notebook_execution_schedules"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `list_notebook_execution_schedules`

使用此工具列出您的 Colab Enterprise 筆記本執行排程。格式：'projects/{project_id}/locations/{region}'。重要：{region} 請使用目前上下文中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。重要：如果傳回的清單為空，表示此位置目前沒有任何排程；這並非系統故障。在這種情況下，您應告知使用者，並詢問對方是否想使用 create_notebook_execution_schedule 工具建立新排程。

下列範例示範如何使用 `curl` 呼叫 `list_notebook_execution_schedules` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "list_notebook_execution_schedules", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`ScheduleService.ListSchedules` 的請求訊息。

### ListSchedulesRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "filter": string, "pageSize": integer, "pageToken": string, "orderBy": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要從中列出 Schedules 的位置資源名稱。格式： `projects/{project}/locations/{location}` |
| `filter` | `string` 列出符合篩選運算式的排程。支援下列欄位：- `display_name`：支援 `=`、`!=` 比較與 `:` 萬用字元。- `state`：支援 `=` 與 `!=` 比較。- `request`：支援檢查是否存在。（例如 `create_pipeline_job_request:*` --\> 排程具有 create_pipeline_job_request）。- `create_time`：支援 `=`、`!=`、`<`、`>`、`<=`、`>=` 比較。值必須為 RFC 3339 格式。- `start_time`：支援 `=`、`!=`、`<`、`>`、`<=`、`>=` 比較。值必須為 RFC 3339 格式。- `end_time`：支援 `=`、`!=`、`<`、`>`、`<=`、`>=` 比較與 `:*` 存在檢查。值必須為 RFC 3339 格式。- `next_run_time`：支援 `=`、`!=`、`<`、`>`、`<=`、`>=` 比較。值必須為 RFC 3339 格式。篩選運算式可使用邏輯運算子（`NOT`、`AND` 與 `OR`）。定義篩選運算式的語法以 <https://google.aip.dev/160>。範例：- `state="ACTIVE" AND display_name:"my_schedule_*"` - `NOT display_name="my_schedule"` - `create_time>"2021-05-18T00:00:00Z"` - `end_time>"2021-05-18T00:00:00Z" OR NOT end_time:*` - `create_pipeline_job_request:*` |
| `pageSize` | `integer` 標準清單頁面大小。如果未指定，預設為 100。|
| `pageToken` | `string` 標準清單頁面 token。通常透過前一次 `ScheduleService.ListSchedules` 呼叫的 `ListSchedulesResponse.next_page_token` 取得。|
| `orderBy` | `string` 以逗號分隔的欄位清單，用於排序。預設排序順序為遞增順序。在欄位名稱後加上 "desc" 可改為遞減排序。可以提供多個 order_by 欄位。例如，使用 "create_time desc, end_time" 會先依建立時間遞減排序結果，如果有多個排程具有相同的建立時間，再依結束時間遞增排序。如果未指定 order_by，預設會以 create_time 遞減排序。支援的欄位：- `create_time` - `start_time` - `end_time` - `next_run_time` |

## 輸出結構描述

`ScheduleService.ListSchedules` 的回應訊息。

### ListSchedulesResponse

| JSON 表示法 |
|---|
| ``` { "schedules": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Schedule`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `schedules[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Schedule`)`` 請求頁面中的 Schedules 清單。|
| `nextPageToken` | `string` 用於擷取下一頁結果的 token。請將其傳遞至 `ListSchedulesRequest.page_token` 以取得該頁面。|

### Schedule

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "startTime": string, "endTime": string, "maxRunCount": string, "startedRunCount": string, "state": enum (`State`), "createTime": string, "updateTime": string, "nextRunTime": string, "lastPauseTime": string, "lastResumeTime": string, "maxConcurrentRunCount": string, "maxConcurrentActiveRunCount": string, "allowQueueing": boolean, "catchUp": boolean, "lastScheduledRunResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RunResponse`) }, // Union field `time_specification` can be only one of the following: "cron": string // End of list of possible types for union field `time_specification`. // Union field `request` can be only one of the following: "createPipelineJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CreatePipelineJobRequest`) }, "createNotebookExecutionJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CreateNotebookExecutionJobRequest`) } // End of list of possible types for union field `request`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 不可變更。Schedule 的資源名稱。|
| `displayName` | `string` 必填。使用者提供的 Schedule 名稱。名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。|
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。可排定首次執行的時間戳記。如果未指定，預設為 Schedule 建立時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。之後不再排定新執行的時間戳記。如果已指定，當到達 end_time 或 scheduled_run_count \>= max_run_count 時，排程即完成。如果未指定，新的執行會持續排定，直到此 Schedule 暫停或刪除為止。已排定的執行仍可完成。如果未指定，則為未設定。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `maxRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。排程的執行次數上限。如果已指定，當 started_run_count \>= max_run_count 或到達 end_time 時，排程即完成。如果未指定，新的執行會持續排定，直到此 Schedule 暫停或刪除為止。已排定的執行仍可完成。如果未指定，則為未設定。|
| `startedRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此排程已啟動的執行次數。|
| `state` | ``enum (`State`)`` 僅供輸出。此 Schedule 的狀態。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 建立的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 更新的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `nextRunTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 應排定下一次執行的時間戳記。next_run_time 位於過去表示執行正在落後於排程啟動。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `lastPauseTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 最近一次暫停的時間戳記。如果從未暫停，則為未設定。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `lastResumeTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 最近一次從暫停恢復的時間戳記。如果從未從暫停恢復，則為未設定。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `maxConcurrentRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。此 Schedule 可同時啟動的執行次數上限。這是啟動排定請求的上限，而非請求所建立的作業／工作執行的上限（如果適用）。|
| `maxConcurrentActiveRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。指定此 Schedule 可同時執行的作用中執行次數上限。此欄位限制可同時處於非最終狀態的執行次數。目前此欄位僅支援 CreatePipelineJobRequest 類型的請求。|
| `allowQueueing` | `boolean` 選填。達到 max_concurrent_runs 上限時，是否可將新的排定執行排入佇列。如果設為 true，新的執行會排入佇列而非略過。預設為 false。|
| `catchUp` | `boolean` 僅供輸出。排程從 PAUSED 狀態恢復時，是否回填錯過的執行。如果設為 true，所有錯過的執行都會排定。新的執行會在回填完成後排定。預設為 false。|
| `lastScheduledRunResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RunResponse`)`` 僅供輸出。最近一次排定執行的回應。這是啟動排定請求的回應，而非請求所建立的作業／工作執行的回應（如果適用）。如果尚未排定任何執行，則為未設定。|
| Union field `time_specification`。必填。啟動排定執行的時間規格。 `time_specification` 只能是下列其中之一：||
| `cron` | `string` Cron 排程（<https://en.wikipedia.org/wiki/Cron>）啟動排定的執行作業。如要明確設定 cron 排程的時區，請在 cron 排程前加上前置詞："CRON_TZ=${IANA_TIME_ZONE}" 或 "TZ=${IANA_TIME_ZONE}"。${IANA_TIME_ZONE} 只能是 IANA 時區資料庫中的有效字串。例如："CRON_TZ=America/New_York 1 \* \* \* \*"，或 "TZ=America/New_York 1 \* \* \* \*"。|
| Union field `request`。必填。用於啟動排定執行的 API 請求範本。請求範本不支援使用者指定的 ID。 `request` 只能是下列其中之一：||
| `createPipelineJobRequest` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CreatePipelineJobRequest`)`` `PipelineService.CreatePipelineJob` 的請求。CreatePipelineJobRequest.parent 欄位為必填（格式：projects/{project}/locations/{location}）。|
| `createNotebookExecutionJobRequest` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CreateNotebookExecutionJobRequest`)`` `NotebookService.CreateNotebookExecutionJob` 的請求。|

### CreatePipelineJobRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "pipelineJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJob`) }, "pipelineJobId": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要在其中建立 PipelineJob 的位置資源名稱。格式： `projects/{project}/locations/{location}` |
| `pipelineJob` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJob`)`` 必填。要建立的 PipelineJob。|
| `pipelineJobId` | `string` 要用於 PipelineJob 的 ID，將成為 PipelineJob 名稱的最後一個組成部分。如果未提供，系統會自動產生 ID。此值應少於 128 個字元，有效字元為 `/[a-z][0-9]-/`。|

### PipelineJob

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "pipelineSpec": { object }, "state": enum (`PipelineState`), "jobDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJobDetail`) }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "labels": { string: string, ... }, "runtimeConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RuntimeConfig`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "serviceAccount": string, "network": string, "reservedIpRanges": [ string ], "pscInterfaceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PscInterfaceConfig`) }, "templateUri": string, "templateMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTemplateMetadata`) }, "scheduleName": string, "preflightValidations": boolean } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。PipelineJob 的資源名稱。|
| `displayName` | `string` Pipeline 的顯示名稱。名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管道建立時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管道開始時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管道結束時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 PipelineJob 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `pipelineSpec` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 管道的已編譯定義，以 `JSON` 物件表示。定義管道的結構，包含其元件、工作與參數。此規格由編譯定義於 `Python` 並使用 `Kubeflow Pipelines SDK`的管道函式產生。|
| `state` | ``enum (`PipelineState`)`` 僅供輸出。工作的詳細狀態。|
| `jobDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJobDetail`)`` 僅供輸出。管道執行的詳細資訊。清單檢視中不提供。|
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。管道執行期間發生的錯誤。僅在管道狀態為 FAILED 或 CANCELLED 時填入。|
| `labels` | `map (key: string, value: string)` 使用者定義中繼資料的標籤，用於整理 PipelineJob。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。請參閱 <https://goo.gl/xmQnxf> ，以取得更多標籤資訊與範例。請注意，Agent Platform Pipelines 有一些保留的標籤鍵。- `vertex-ai-pipelines-run-billing-id`，使用者設定的值將遭到覆寫。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `runtimeConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RuntimeConfig`)`` 管道的執行階段設定。|
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` pipelineJob 的客戶代管加密金鑰規格。如果已設定，此 PipelineJob 及其所有子資源都會由此金鑰保護。|
| `serviceAccount` | `string` 管道工作負載執行時使用的服務帳戶。如果未指定，將使用專案中的 Compute Engine 預設服務帳戶。請參閱 <https://cloud.google.com/compute/docs/access/service-accounts#default_service_account> 啟動管道的使用者必須具備 `iam.serviceAccounts.actAs` 對此服務帳戶的權限。|
| `network` | `string` Compute Engine 的完整名稱 [網路](https://docs.cloud.google.com/compute/docs/networks-and-firewalls#networks) ，Pipeline Job 的工作負載應與其對接。例如， `projects/12345/global/networks/myVPC`。 [格式](https://docs.cloud.google.com/compute/docs/reference/rest/v1/networks/insert) 的格式為 `projects/{project}/global/networks/{network}`。其中 {project} 為專案編號，例如 `12345`，且 {network} 為網路名稱。網路必須已設定 Private services access。Pipeline job 會將網路設定套用至正在啟動的 Google Cloud 資源（如果已套用），例如 Agent Platform Training 或 Dataflow 工作。如果未指定，工作負載不會與任何網路對接。|
| `reservedIpRanges[]` | `string` 可在 VPC 網路下用於此 Pipeline Job 工作負載的保留 IP 範圍名稱清單。如果已設定，我們會將 Pipeline Job 的工作負載部署在提供的 IP 範圍內。否則，工作將部署到提供的 VPC 網路下的任何 IP 範圍。範例：\['vertex-ai-ip-range'\]。|
| `pscInterfaceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PscInterfaceConfig`)`` 選填。PipelineJob 的 PSC-I 設定。|
| `templateUri` | `string` 範本 uri，如果 `PipelineJob.pipeline_spec`為空，將從此處下載。目前僅支援來自 Vertex Template Registry \& Gallery 的 uri。請參閱 <https://cloud.google.com/vertex-ai/docs/pipelines/create-pipeline-template>。|
| `templateMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTemplateMetadata`)`` 僅供輸出。管道範本中繼資料。如果 `PipelineJob.template_uri` 來自支援的範本登錄，會填入欄位。|
| `scheduleName` | `string` 僅供輸出。排程資源名稱。僅在 Pipeline 由 Schedule API 建立時傳回。|
| `preflightValidations` | `boolean` 選填。是否在建立工作前執行元件層級驗證。|

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含）（相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。|
| `nanos` | `integer` 以奈秒解析度表示的非負秒小數。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值仍必須具有向前計時的非負 nanos 值。必須介於 0 與 999,999,999 之間（含）。|

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。 `kind` 只能是下列其中之一：||
| `nullValue` | `null` 代表 JSON `null`。|
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法表示大型 Int64 值，因為 JSON 格式通常不在其數字類型中支援這些值。|
| `stringValue` | `string` 代表 JSON 字串。|
| `boolValue` | `boolean` 代表 JSON 布林值（`true` 或 `false` 的 JSON 字面值）。|
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。|
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。|

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態類型值的重複欄位。|

### PipelineJobDetail

| JSON 表示法 |
|---|
| ``` { "pipelineContext": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`) }, "pipelineRunContext": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`) }, "taskDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskDetail`) } ] } ``` |

| 欄位 ||
|---|---|
| `pipelineContext` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`)`` 僅供輸出。管道的 context。|
| `pipelineRunContext` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`)`` 僅供輸出。目前管道執行的 context。|
| `taskDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskDetail`)`` 僅供輸出。管道下工作的執行階段詳細資訊。|

### Context

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "parentContexts": [ string ], "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 不可變更。Context 的資源名稱。|
| `displayName` | `string` 使用者提供的 Context 顯示名稱。最多可為 128 個 Unicode 字元。|
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新的 eTag。如果未設定，將進行盲目「覆寫」更新。|
| `labels` | `map (key: string, value: string)` 使用者定義中繼資料的標籤，用於整理您的 Contexts。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。一個 Context 最多可關聯 64 個使用者標籤（不含系統標籤）。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Context 建立的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Context 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `parentContexts[]` | `string` 僅供輸出。此 Context 的父系 Context 資源名稱清單。一個 Context 最多可有 10 個 parent_contexts。|
| `schemaTitle` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本預期會在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區中的結構描述。|
| `schemaVersion` | `string` 要使用的 schema_name 中的結構描述版本。結構描述標題與版本預期會在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區中的結構描述。|
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Context 的屬性。頂層中繼資料鍵的前後空格將遭到修剪。此欄位的大小不得超過 200KB。|
| `description` | `string` Context 的描述 |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### PipelineTaskDetail

| JSON 表示法 |
|---|
| ``` { "taskId": string, "parentTaskId": string, "taskName": string, "createTime": string, "startTime": string, "endTime": string, "executorDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskExecutorDetail`) }, "state": enum (`State`), "execution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Execution`) }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "pipelineTaskStatus": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskStatus`) } ], "inputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`) }, ... }, "outputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`) }, ... }, "taskUniqueName": string } ``` |

| 欄位 ||
|---|---|
| `taskId` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。系統產生的工作 ID。|
| `parentTaskId` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。如果工作位於元件範圍內，為父系工作的 ID。如果工作位於根層級，則為空。|
| `taskName` | `string` 僅供輸出。在 `pipeline_spec`中定義的工作的使用者指定名稱。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作建立時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作開始時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作結束時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `executorDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskExecutorDetail`)`` 僅供輸出。詳細執行資訊。|
| `state` | ``enum (`State`)`` 僅供輸出。工作的狀態。|
| `execution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Execution`)`` 僅供輸出。工作的執行中繼資料。|
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。工作執行期間發生的錯誤。僅在工作狀態為 FAILED 或 CANCELLED 時填入。|
| `pipelineTaskStatus[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskStatus`)`` 僅供輸出。工作狀態清單。此欄位會記錄工作狀態隨時間的變化。|
| `inputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`))`` 僅供輸出。工作的執行階段輸入成品。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `outputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`))`` 僅供輸出。工作的執行階段輸出成品。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `taskUniqueName` | `string` 僅供輸出。工作的唯一名稱。此欄位用於重新執行 pipeline job。Console UI 與 Agent Platform SDK 將支援觸發 pipeline job 重新執行。此名稱是將所有父系工作名稱與工作名稱串連而成。例如，如果名為 "child_task" 的工作有一個名為 "parent_task_1" 的父系工作，而 parent task 1 有一個名為 "parent_task_2" 的父系工作，工作唯一名稱將為 "parent_task_2.parent_task_1.child_task"。|

### PipelineTaskExecutorDetail

| JSON 表示法 |
|---|
| ``` { // Union field `details` can be only one of the following: "containerDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ContainerDetail`) }, "customJobDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CustomJobDetail`) } // End of list of possible types for union field `details`. } ``` |

| 欄位 ||
|---|---|
| Union field `details`。 `details` 只能是下列其中之一：||
| `containerDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ContainerDetail`)`` 僅供輸出。容器執行器的詳細資訊。|
| `customJobDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CustomJobDetail`)`` 僅供輸出。自訂工作執行器的詳細資訊。|

### ContainerDetail

| JSON 表示法 |
|---|
| ``` { "mainJob": string, "preCachingCheckJob": string, "failedMainJobs": [ string ], "failedPreCachingCheckJobs": [ string ] } ``` |

| 欄位 ||
|---|---|
| `mainJob` | `string` 僅供輸出。 `CustomJob` 的名稱，用於主容器執行。|
| `preCachingCheckJob` | `string` 僅供輸出。 `CustomJob` 的名稱，用於預先快取檢查容器執行。如果 `PipelineJob.pipeline_spec` 指定生命週期事件中的 `pre_caching_check` 生命週期事件中的 hook。|
| `failedMainJobs[]` | `string` 僅供輸出。先前失敗的 `CustomJob` 的名稱，用於主容器執行。清單包含依時間順序排列的所有嘗試。|
| `failedPreCachingCheckJobs[]` | `string` 僅供輸出。先前失敗的 `CustomJob` 的名稱，用於預先快取檢查容器執行。如果 `PipelineJob.pipeline_spec` 指定生命週期事件中的 `pre_caching_check` 生命週期事件中的 hook。清單包含依時間順序排列的所有嘗試。|

### CustomJobDetail

| JSON 表示法 |
|---|
| ``` { "job": string, "failedJobs": [ string ] } ``` |

| 欄位 ||
|---|---|
| `job` | `string` 僅供輸出。 `CustomJob`的名稱。|
| `failedJobs[]` | `string` 僅供輸出。先前失敗的 `CustomJob`。清單包含依時間順序排列的所有嘗試。|

### Execution

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "state": enum (`State`), "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。Execution 的資源名稱。|
| `displayName` | `string` 使用者提供的 Execution 顯示名稱。最多可為 128 個 Unicode 字元。|
| `state` | ``enum (`State`)`` 此 Execution 的狀態。這是 Execution 的屬性，不代表或反映任何進行中的程序。此屬性由用戶端管理（例如 Agent Platform Pipelines），系統不會規定或檢查狀態轉換的有效性。|
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新的 eTag。如果未設定，將進行盲目「覆寫」更新。|
| `labels` | `map (key: string, value: string)` 使用者定義中繼資料的標籤，用於整理您的 Executions。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。一個 Execution 最多可關聯 64 個使用者標籤（不含系統標籤）。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Execution 建立的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Execution 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `schemaTitle` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本預期會在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區中的結構描述。|
| `schemaVersion` | `string` 要使用的 `schema_title` 中的結構描述版本。結構描述標題與版本預期會在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區中的結構描述。|
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Execution 的屬性。頂層中繼資料鍵的前後空格將遭到修剪。此欄位的大小不得超過 200KB。|
| `description` | `string` Execution 的描述 |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code`的列舉值。|
| `message` | `string` 供開發人員閱讀的錯誤訊息，應以英文撰寫。任何供使用者閱讀的錯誤訊息都應本地化，並以 `google.rpc.Status.details` 欄位傳送，或由用戶端本地化。|
| `details[]` | `object` 承載錯誤詳細資訊的訊息清單。API 可使用一組通用的訊息類型。包含任意類型欄位的物件。額外的欄位 `"@type"` 包含用於識別類型的 URI。範例： `{ "id": 1234, "@type": "types.example.com/standard/id" }`。|

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 使用由結尾為斜線的前置詞與完整類型名稱組成的 URI 參照，識別已序列化的 Protobuf 訊息類型。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 必須是標準形式、不含前導圓點的完整類型名稱。請勿在這些 URI 參照上寫入配置，以免用戶端嘗試聯繫它們。前置詞可任意指定，Protobuf 實作預期會直接去除最後一個 `/` 之前的所有內容，以識別類型。 `type.googleapis.com/` 是某些舊版實作要求的常見預設前置詞。此前置詞並不表示類型的來源，且包含它的 URI 預期不會回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言）：參照內容只能由英數字元、百分比編碼跳脫字元，以及下列集合中的字元組成（不含外層反引號）： `/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其反跳脫，以免與現有剖析器混淆。例如， `type.googleapis.com%2FFoo` 應予以拒絕。在原始設計中， `Any`，當時曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作，且認為聯繫這些網址有問題並有潛在安全疑慮。請勿嘗試聯繫類型網址。|
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述的類型的 Protobuf 序列化內容。base64 編碼的字串。|

### PipelineTaskStatus

| JSON 表示法 |
|---|
| ``` { "updateTime": string, "state": enum (`State`), "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) } } ``` |

| 欄位 ||
|---|---|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此狀態的更新時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `state` | ``enum (`State`)`` 僅供輸出。工作的狀態。|
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。狀態期間發生的錯誤。當狀態為任何非最終狀態（PENDING/RUNNING/CANCELLING）或 FAILED 狀態時，可能會設定此欄位。如果狀態為 FAILED，此處的錯誤為最終錯誤，不會重試。如果狀態為非最終狀態，錯誤表示正在重試的系統錯誤。|

### InputsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`)`` |

### ArtifactList

| JSON 表示法 |
|---|
| ``` { "artifacts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Artifact`) } ] } ``` |

| 欄位 ||
|---|---|
| `artifacts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Artifact`)`` 僅供輸出。成品中繼資料清單。|

### Artifact

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "uri": string, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "state": enum (`State`), "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。Artifact 的資源名稱。|
| `displayName` | `string` 使用者提供的 Artifact 顯示名稱。最多可為 128 個 Unicode 字元。|
| `uri` | `string` 成品檔案的統一資源識別碼。如果沒有實際的成品檔案，可能為空。|
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新的 eTag。如果未設定，將進行盲目「覆寫」更新。|
| `labels` | `map (key: string, value: string)` 使用者定義中繼資料的標籤，用於整理您的 Artifacts。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。一個 Artifact 最多可關聯 64 個使用者標籤（不含系統標籤）。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Artifact 建立的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Artifact 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `state` | ``enum (`State`)`` 此 Artifact 的狀態。這是 Artifact 的屬性，不代表或反映任何進行中的程序。此屬性由用戶端管理（例如 Agent Platform Pipelines），系統不會規定或檢查狀態轉換的有效性。|
| `schemaTitle` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本預期會在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區中的結構描述。|
| `schemaVersion` | `string` 要使用的 schema_name 中的結構描述版本。結構描述標題與版本預期會在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區中的結構描述。|
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Artifact 的屬性。頂層中繼資料鍵的前後空格將遭到修剪。此欄位的大小不得超過 200KB。|
| `description` | `string` Artifact 的描述 |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### OutputsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`)`` |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### RuntimeConfig

| JSON 表示法 |
|---|
| ``` { "parameters": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Value_1`) }, ... }, "gcsOutputDirectory": string, "parameterValues": { string: value, ... }, "failurePolicy": enum (`PipelineFailurePolicy`), "inputArtifacts": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.InputArtifact`) }, ... } } ``` |

| 欄位 ||
|---|---|
| `parameters (deprecated)` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Value_1`))`` > [!WARNING] > 此項目已淘汰！已淘汰。請改用 `RuntimeConfig.parameter_values` 。PipelineJob 的執行階段參數。這些參數將傳入 `PipelineJob.pipeline_spec` ，以在執行階段取代預留位置。此欄位適用於使用 `PipelineJob.pipeline_spec.schema_version` 2.0.0 以下版本建置的管道，例如使用 Kubeflow Pipelines SDK 1.8 以下版本建置的管道。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `gcsOutputDirectory` | `string` 必填。Cloud Storage bucket 中的路徑，將視為管道的根輸出目錄。系統會使用此路徑產生輸出成品的路徑。成品路徑會以下列子路徑模式產生 `{job_id}/{task_id}/{output_key}` ，位於指定的輸出目錄之下。此管道中指定的服務帳戶必須具備 `storage.objects.get` 與 `storage.objects.create` 對此 bucket 的權限。|
| `parameterValues` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` PipelineJob 的執行階段參數。這些參數將傳入 `PipelineJob.pipeline_spec` ，以在執行階段取代預留位置。此欄位適用於使用 `PipelineJob.pipeline_spec.schema_version` 2.1.0 建置的管道，例如使用 Kubeflow Pipelines SDK 1.9 以上版本與 v2 DSL 建置的管道。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `failurePolicy` | ``enum (`PipelineFailurePolicy`)`` 代表管道的失敗政策。目前管道的預設行為是持續執行，直到沒有更多工作可以執行為止，亦稱為 PIPELINE_FAILURE_POLICY_FAIL_SLOW。不過，如果管道設為 PIPELINE_FAILURE_POLICY_FAIL_FAST，當某個工作失敗時，管道會停止排定任何新工作。任何已排定的工作會繼續執行至完成。|
| `inputArtifacts` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.InputArtifact`))`` PipelineJob 的執行階段成品。鍵為輸入成品名稱，值為其中一個 InputArtifact。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|

### ParametersEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Value_1`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Value_1`)`` |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `value` can be only one of the following: "intValue": string, "doubleValue": number, "stringValue": string // End of list of possible types for union field `value`. } ``` |

| 欄位 ||
|---|---|
| Union field `value`。 `value` 只能是下列其中之一：||
| `intValue` | `string (https://developers.google.com/discovery/v1/type-format format)` 整數值。|
| `doubleValue` | `number` 雙精度浮點數值。|
| `stringValue` | `string` 字串值。|

### ParameterValuesEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### InputArtifactsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.InputArtifact`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.InputArtifact`)`` |

### InputArtifact

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "artifactId": string // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。 `kind` 只能是下列其中之一：||
| `artifactId` | `string` 來自 MLMD 的成品資源 ID，為成品資源名稱的最後一段： `projects/{project}/locations/{location}/metadataStores/default/artifacts/{artifact_id}`。成品必須與管道位於同一專案、位置與預設 metadatastore。|

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用於保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。|

### PscInterfaceConfig

| JSON 表示法 |
|---|
| ``` { "networkAttachment": string, "dnsPeeringConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.DnsPeeringConfig`) } ] } ``` |

| 欄位 ||
|---|---|
| `networkAttachment` | `string` 選填。Compute Engine [網路附加的名稱](https://cloud.google.com/vpc/docs/about-network-attachments) ，用於附加至區域與使用者專案內的資源。如要指定此欄位，您必須已 [建立網路附加](https://cloud.google.com/vpc/docs/create-manage-network-attachments#create-network-attachments)。此欄位僅用於使用 PSC-I 的資源。|
| `dnsPeeringConfigs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.DnsPeeringConfig`)`` 選填。DNS 對接設定。指定後，Agent Platform 會嘗試在租戶專案 VPC 中設定 DNS 對接區域，使用目標網路的 Cloud DNS 解析指定的網域。使用者必須在目標專案上將 dns.peer 角色授予 Agent Platform Service Agent。|

### DnsPeeringConfig

| JSON 表示法 |
|---|
| ``` { "domain": string, "targetProject": string, "targetNetwork": string } ``` |

| 欄位 ||
|---|---|
| `domain` | `string` 必填。正在對接的區域的 DNS 名稱後綴，例如 "my-internal-domain.corp."。必須以圓點結尾。|
| `targetProject` | `string` 必填。代管包含 'domain' 的 Cloud DNS 代管區域的專案 ID。Agent Platform Service Agent 在此專案上需要 dns.peer 角色。|
| `targetNetwork` | `string` 必填。target_project 中可見 'domain' 所指定 DNS 區域的 VPC 網路名稱。|

### PipelineTemplateMetadata

| JSON 表示法 |
|---|
| ``` { "version": string } ``` |

| 欄位 ||
|---|---|
| `version` | `string` artifact registry 中的 version_name。如果 `PipelineJob.template_uri` 來自支援的範本登錄，輸出中一定會顯示。格式為 "sha256:abcdef123456..."。|

### CreateNotebookExecutionJobRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "notebookExecutionJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`) }, "notebookExecutionJobId": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要在其中建立 NotebookExecutionJob 的位置資源名稱。格式： `projects/{project}/locations/{location}` |
| `notebookExecutionJob` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`)`` 必填。要建立的 NotebookExecutionJob。|
| `notebookExecutionJobId` | `string` 選填。使用者指定的 NotebookExecutionJob ID。|

### NotebookExecutionJob

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "executionTimeout": string, "scheduleResourceName": string, "jobState": enum (`JobState`), "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "kernelName": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, // Union field `notebook_source` can be only one of the following: "dataformRepositorySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`) }, "gcsNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`) }, "directNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`) } // End of list of possible types for union field `notebook_source`. // Union field `environment_spec` can be only one of the following: "notebookRuntimeTemplateResourceName": string, "customEnvironmentSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`) } // End of list of possible types for union field `environment_spec`. // Union field `execution_sink` can be only one of the following: "gcsOutputUri": string // End of list of possible types for union field `execution_sink`. // Union field `execution_identity` can be only one of the following: "executionUser": string, "serviceAccount": string // End of list of possible types for union field `execution_identity`. // Union field `runtime_environment` can be only one of the following: "workbenchRuntime": { object (`WorkbenchRuntime`) } // End of list of possible types for union field `runtime_environment`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。此 NotebookExecutionJob 的資源名稱。格式： `projects/{project_id}/locations/{location}/notebookExecutionJobs/{job_id}` |
| `displayName` | `string` NotebookExecutionJob 的顯示名稱。名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。|
| `executionTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 執行工作以秒為單位的最長執行時間（預設為 86400s / 24 hrs）。以不超過九位小數的秒數表示的持續時間，結尾為「`s`」。範例： `"3.5s"`。|
| `scheduleResourceName` | `string` 如果此工作由排程觸發，該排程的資源名稱。格式： `projects/{project_id}/locations/{location}/schedules/{schedule_id}` |
| `jobState` | ``enum (`JobState`)`` 僅供輸出。NotebookExecutionJob 的狀態。|
| `status` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。NotebookExecutionJob 完成時會填入此欄位。筆記本執行期間發生錯誤時，會填入錯誤詳細資訊。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 建立的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `labels` | `map (key: string, value: string)` 使用者定義中繼資料的標籤，用於整理 NotebookExecutionJobs。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。請參閱 <https://goo.gl/xmQnxf> ，以取得更多標籤資訊與範例。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前置詞，且不可變更。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `kernelName` | `string` 筆記本執行期間要使用的核心名稱。如果未設定，則使用預設核心。|
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` 筆記本執行工作的客戶代管加密金鑰規格。如果 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookRuntimeTemplate` 具有加密規格，此欄位會自動填入。|
| Union field `notebook_source`。輸入筆記本。 `notebook_source` 只能是下列其中之一：||
| `dataformRepositorySource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`)`` 指向單一檔案筆記本存放區的 Dataform Repository。|
| `gcsNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`)`` 指向 ipynb 檔案的 Cloud Storage url。格式： `gs://bucket/notebook_file.ipynb` |
| `directNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`)`` 輸入筆記本檔案的內容。|
| Union field `environment_spec`。執行工作要使用的運算設定。 `environment_spec` 只能是下列其中之一：||
| `notebookRuntimeTemplateResourceName` | `string` 要用來取得運算設定的 NotebookRuntimeTemplate。|
| `customEnvironmentSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`)`` 執行工作的自訂運算設定。|
| Union field `execution_sink`。儲存筆記本執行結果的位置。 `execution_sink` 只能是下列其中之一：||
| `gcsOutputUri` | `string` 要將結果上傳到的 Cloud Storage 位置。格式： `gs://bucket-name` |
| Union field `execution_identity`。要以其身分執行工作的身分。 `execution_identity` 只能是下列其中之一：||
| `executionUser` | `string` 要以其身分執行工作的使用者電子郵件。僅 Colab 執行階段支援。|
| `serviceAccount` | `string` 要以其身分執行工作的服務帳戶。|
| Union field `runtime_environment`。筆記本執行工作的執行階段環境。如果未指定，則使用 Colab 的預設執行階段。 `runtime_environment` 只能是下列其中之一：||
| `workbenchRuntime` | ``object (`WorkbenchRuntime`)`` 筆記本執行要使用的 Workbench 執行階段設定。|

### DataformRepositorySource

| JSON 表示法 |
|---|
| ``` { "dataformRepositoryResourceName": string, "commitSha": string } ``` |

| 欄位 ||
|---|---|
| `dataformRepositoryResourceName` | `string` Dataform Repository 的資源名稱。格式： `projects/{project_id}/locations/{location}/repositories/{repository_id}` |
| `commitSha` | `string` 讀取存放區時要使用的認可 SHA。如果未設定，檔案將以 HEAD 讀取。|

### GcsNotebookSource

| JSON 表示法 |
|---|
| ``` { "uri": string, "generation": string } ``` |

| 欄位 ||
|---|---|
| `uri` | `string` 指向 ipynb 檔案的 Cloud Storage uri。格式： `gs://bucket/notebook_file.ipynb` |
| `generation` | `string` 要讀取的 Cloud Storage 物件版本。如果未設定，則讀取物件的目前版本。請參閱 <https://cloud.google.com/storage/docs/metadata#generation-number>。|

### DirectNotebookSource

| JSON 表示法 |
|---|
| ``` { "content": string } ``` |

| 欄位 ||
|---|---|
| `content` | `string (https://developers.google.com/discovery/v1/type-format format)` 輸入筆記本檔案經 base64 編碼的內容。base64 編碼的字串。|

### CustomEnvironmentSpec

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`) }, "persistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`) } } ``` |

| 欄位 ||
|---|---|
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`)`` 執行工作的單一機器規格。|
| `persistentDiskSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`)`` 執行工作要附加的持續性磁碟規格。|
| `networkSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`)`` 執行工作要使用的網路設定。|

### MachineSpec

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`) } } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 不可變更。機器的類型。請參閱 [支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types) 請參閱 [支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `DeployedModel` 此欄位為選填，預設值為 `n1-standard-2`。對於 `BatchPredictionJob` ，或作為 `WorkerPoolSpec` 的一部分，此欄位為必填。|
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可附加到機器的加速器類型，依據 `accelerator_count`。|
| `acceleratorCount` | `integer` 要附加到機器的加速器數量。對於加速器最佳化機器類型（<https://cloud.google.com/compute/docs/accelerator-optimized-machines>，機器有 N 個 GPU 時，可將 accelerator_count 設為 1 到 N。如果 accelerator_count 小於或等於 N / 2，Vertex 會將模型的副本共同排程到同一部 VM，以節省成本。例如，如果機器類型為 a3-highgpu-8g（有 8 個 H100 GPU），可將 accelerator_count 設為 1 到 8。如果 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型副本共同排程到同一部 VM，以節省成本。共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給該 VM 上的副本。例如，可預期在 8 GPU VM 上要求 2 個 GPU 的共同排程副本，會收到該 VM 25% 的 CPU、記憶體與儲存空間。請注意，此功能與 \[multihost_gpu_node_count\]\[\] 不相容。設定 multihost_gpu_node_count 後，將不會啟用共同排程。|
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定後，請求的加速器會分割成較小的 GPU 分割區。例如，如果請求 8 個 NVIDIA A100 GPU，且 gpu_partition_size="1g.10gb"，服務會建立 8 \* 7 = 56 個已分割的 MIG 執行個體。分割區大小必須是請求的加速器支援的值。請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions) ，以查看可用的分割區大小。如果已設定，accelerator_count 應設為 1。|
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 提供的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。|
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何使用預訂的設定。|

### ReservationAffinity

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| 欄位 ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預訂親和性類型。|
| `key` | `string` 選填。對應於預訂資源的標籤鍵。如要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 作為鍵，並指定預訂的名稱作為其值。|
| `values[]` | `string` 選填。對應於預訂資源的標籤值。必須是預訂或預訂區塊的完整資源名稱。|

### PersistentDiskSpec

| JSON 表示法 |
|---|
| ``` { "diskType": string, "diskSizeGb": string } ``` |

| 欄位 ||
|---|---|
| `diskType` | `string` 磁碟類型（預設為 "pd-standard"）。有效值："pd-ssd"（Persistent Disk 固態硬碟）"pd-standard"（Persistent Disk 傳統硬碟）"pd-balanced"（平衡型 Persistent Disk）"pd-extreme"（極限型 Persistent Disk）|
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 磁碟大小（以 GB 為單位，預設為 100GB）。|

### NetworkSpec

| JSON 表示法 |
|---|
| ``` { "enableInternetAccess": boolean, "network": string, "subnetwork": string } ``` |

| 欄位 ||
|---|---|
| `enableInternetAccess` | `boolean` 是否啟用公開網際網路存取。預設為 false。|
| `network` | `string` Compute Engine 的完整名稱 [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) |
| `subnetwork` | `string` 此執行個體所在的子網路名稱。格式： `projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 與 +315,576,000,000 之間（含）。注意：這些邊界值的計算方式為：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 以奈秒解析度表示的時間跨度的帶正負號秒小數。不到一秒的持續時間以 0 `seconds` 欄位，以及正值或負值的 `nanos` 欄位。對於持續時間達一秒以上的情況， `nanos` 欄位的值必須與 `seconds` 欄位的正負號相同。必須介於 -999,999,999 與 +999,999,999 之間（含）。|

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### RunResponse

| JSON 表示法 |
|---|
| ``` { "scheduledRunTime": string, "runResponse": string } ``` |

| 欄位 ||
|---|---|
| `scheduledRunTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 根據使用者指定的排程排定的執行時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `runResponse` | `string` 排定執行的回應。|

### Tool Annotations

破壞性提示：❌ | 冪等性提示：✅ | 唯讀提示：✅ | 開放世界提示：❌