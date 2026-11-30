---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_notebook_execution_schedule"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `get_notebook_execution_schedule`

使用此工具取得特定 notebook 執行排程的詳細資料與狀態。格式：'projects/{project_id}/locations/{region}/schedules/{schedule_id}'。重要：對於 {region}，請使用目前上下文中指定的區域。若未指定區域，請提示使用者提供一個。請勿使用「global」。

下列範例示範如何使用 `curl` 呼叫 `get_notebook_execution_schedule` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "get_notebook_execution_schedule", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`ScheduleService.GetSchedule` 的請求訊息。

### GetScheduleRequest

| JSON 表示法 |
|---|
| ``` { "name": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。Schedule 資源的名稱。格式： `projects/{project}/locations/{location}/schedules/{schedule}` |

## 輸出結構描述

Schedule 的執行個體會根據使用者指定的時間規格與 API 請求類型，定期排定執行以發出 API 呼叫。

### Schedule

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "startTime": string, "endTime": string, "maxRunCount": string, "startedRunCount": string, "state": enum (`State`), "createTime": string, "updateTime": string, "nextRunTime": string, "lastPauseTime": string, "lastResumeTime": string, "maxConcurrentRunCount": string, "maxConcurrentActiveRunCount": string, "allowQueueing": boolean, "catchUp": boolean, "lastScheduledRunResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RunResponse`) }, // Union field `time_specification` can be only one of the following: "cron": string // End of list of possible types for union field `time_specification`. // Union field `request` can be only one of the following: "createPipelineJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CreatePipelineJobRequest`) }, "createNotebookExecutionJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CreateNotebookExecutionJobRequest`) } // End of list of possible types for union field `request`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 不可變更。Schedule 的資源名稱。 |
| `displayName` | `string` 必填。使用者提供的 Schedule 名稱。名稱長度最多可達 128 個字元，且可包含任何 UTF-8 字元。 |
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。時間戳記，在此時間之後即可排程首次執行。若未指定，預設為 Schedule 建立時間。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。在此時間戳記之後，無法再排程新的執行。若有指定，則當達到 end_time 或 scheduled_run_count >= max_run_count 時，此排程會完成。若未指定，新的執行會持續被排程，直到此 Schedule 暫停或刪除為止。已排程的執行將允許完成。若未指定則不設定。使用 RFC 3339；產生的輸出一律會以 Z 正規化，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `maxRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。排程的執行次數上限。若指定，當 started_run_count >= max_run_count 或達到 end_time 時，排程即會完成。若未指定，新的執行會持續排定，直到此排程暫停或刪除為止。已排定的執行將允許完成。若未指定則不設定。 |
| `startedRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此排程啟動的執行次數。 |
| `state` | ``enum (`State`)`` 僅供輸出。此 Schedule 的狀態。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 的建立時間戳記。使用 RFC 3339，產生的輸出一律會正規化為 Z，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 的更新時間戳記。使用 RFC 3339，產生的輸出一律會正規化為 Z，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `nextRunTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 應排定下次執行時間的時間戳記。若 next_run_time 落在過去，表示執行作業的啟動已落後排程。使用 RFC 3339；產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `lastPauseTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 上次暫停的時間戳記。若從未暫停則未設定。使用 RFC 3339，產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `lastResumeTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 上次恢復的時間戳記。若從未從暫停恢復，則未設定。使用 RFC 3339，產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `maxConcurrentRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。此 Schedule 可同時啟動的執行次數上限。這是啟動排定請求的上限，而不是執行由這些請求建立的作業/工作（如適用）的上限。 |
| `maxConcurrentActiveRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。指定此 Schedule 可並行執行的作用中執行次數上限。這會限制同時可處於非終止狀態的執行次數。目前，此欄位僅支援類型為 CreatePipelineJobRequest 的請求。 |
| `allowQueueing` | `boolean` 選填。當達到 max_concurrent_runs 上限時，是否可將新的排定執行排入佇列。若設為 true，新的執行會排入佇列，而不是略過。預設為 false。 |
| `catchUp` | `boolean` 僅供輸出。當排程從 PAUSED 狀態恢復時，是否要回填錯過的執行。若設為 true，所有錯過的執行都會被排程。新的執行會在回填完成後排程。預設為 false。 |
| `lastScheduledRunResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RunResponse`)`` 僅供輸出。最後一次排程執行的回應。這是啟動已排程請求的回應，而不是執行由這些請求建立的作業/工作（若適用）的回應。若尚未排程任何執行，則未設定。 |
| Union field `time_specification`。必填。用於啟動排程執行的時間規格。 `time_specification` 只能是下列其中之一： ||
| `cron` | `string` Cron 排程（<https://en.wikipedia.org/wiki/Cron>) 以啟動排程執行。若要明確設定 cron tab 的時區，請在 cron tab 中套用前置字串：「CRON_TZ=${IANA_TIME_ZONE}」或「TZ=${IANA_TIME_ZONE}」。${IANA_TIME_ZONE} 只能是來自 IANA 時區資料庫的有效字串。例如，「CRON_TZ=America/New_York 1 \* \* \* \*」，或「TZ=America/New_York 1 \* \* \* \*」。 |
| Union field `request`。必填。用於啟動排程執行的 API 請求範本。請求範本不支援使用者指定的 ID。 `request` 只能是下列其中之一： ||
| `createPipelineJobRequest` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CreatePipelineJobRequest`)`` 的請求 `PipelineService.CreatePipelineJob`。CreatePipelineJobRequest.parent 欄位為必填（格式：projects/{project}/locations/{location}）。 |
| `createNotebookExecutionJobRequest` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CreateNotebookExecutionJobRequest`)`` 的請求 `NotebookService.CreateNotebookExecutionJob`. |

### CreatePipelineJobRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "pipelineJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJob`) }, "pipelineJobId": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要在其中建立 PipelineJob 的 Location 資源名稱。格式： `projects/{project}/locations/{location}` |
| `pipelineJob` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJob`)`` 必填。要建立的 PipelineJob。 |
| `pipelineJobId` | `string` 要用於 PipelineJob 的 ID，該 ID 會成為 PipelineJob 名稱的最後一個元件。如果未提供，系統會自動產生 ID。此值應小於 128 個字元，有效字元為 `/[a-z][0-9]-/`. |

### PipelineJob

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "pipelineSpec": { object }, "state": enum (`PipelineState`), "jobDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJobDetail`) }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "labels": { string: string, ... }, "runtimeConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RuntimeConfig`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "serviceAccount": string, "network": string, "reservedIpRanges": [ string ], "pscInterfaceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PscInterfaceConfig`) }, "templateUri": string, "templateMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTemplateMetadata`) }, "scheduleName": string, "preflightValidations": boolean } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。PipelineJob 的資源名稱。 |
| `displayName` | `string` Pipeline 的顯示名稱。名稱長度最多可達 128 個字元，且可包含任何 UTF-8 字元。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Pipeline 建立時間。使用 RFC 3339，產生的輸出一律會以 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移量。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Pipeline 開始時間。使用 RFC 3339，產生的輸出一律會以 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移量。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Pipeline 結束時間。使用 RFC 3339，產生的輸出一律會以 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移量。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 PipelineJob 最近一次更新的時間戳記。使用 RFC 3339，其中產生的輸出一律會是 Z-normalized，並使用 0、3、6 或 9 個小數位數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `pipelineSpec` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 編譯後的管線定義，表示為 `JSON` 物件。定義管線的結構，包括其元件、工作與參數。此規格是透過編譯管線函式所產生，該函式定義於 `Python` 使用 `Kubeflow Pipelines SDK`. |
| `state` | ``enum (`PipelineState`)`` 僅供輸出。作業的詳細狀態。 |
| `jobDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJobDetail`)`` 僅供輸出。pipeline run 的詳細資料。無法在清單檢視中取得。|
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。在管線執行期間發生的錯誤。僅在管線的狀態為 FAILED 或 CANCELLED 時填入。 |
| `labels` | `map (key: string, value: string)` 用於組織 PipelineJob 且含有使用者定義中繼資料的標籤。標籤鍵與值長度不得超過 64 個字元（Unicode 碼點），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。請參閱 <https://goo.gl/xmQnxf> 如需標籤的詳細資訊與範例。請注意，Agent Platform Pipelines 有一些保留的標籤鍵。 - `vertex-ai-pipelines-run-billing-id`，使用者設定的值將被覆寫。包含清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `runtimeConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RuntimeConfig`)`` 管線的執行階段設定。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` pipelineJob 的客戶管理加密金鑰規格。若設定，此 PipelineJob 及其所有子資源將受此金鑰保護。 |
| `serviceAccount` | `string` 管道工作負載執行時所使用的服務帳戶。若未指定，將使用專案中的 Compute Engine 預設服務帳戶。請參閱 <https://cloud.google.com/compute/docs/access/service-accounts#default_service_account> 啟動管線的使用者必須具備 `iam.serviceAccounts.actAs` 此服務帳戶的權限。 |
| `network` | `string` Compute Engine 的完整名稱 [網路](https://docs.cloud.google.com/compute/docs/networks-and-firewalls#networks) Pipeline Job 的工作負載應與其對等互連。例如， `projects/12345/global/networks/myVPC`. [格式](https://docs.cloud.google.com/compute/docs/reference/rest/v1/networks/insert) 格式為 `projects/{project}/global/networks/{network}`。其中 {project} 是專案編號，例如 `12345`，且 {network} 是網路名稱。Private services access 必須已針對該網路完成設定。Pipeline 作業會將網路設定套用至正在啟動的 Google Cloud 資源（若有套用），例如 Agent Platform Training 或 Dataflow 作業。若未指定，則工作負載不會與任何網路進行對等互連。 |
| `reservedIpRanges[]` | `string` VPC 網路下保留 IP 範圍的名稱清單，這些 IP 範圍可用於此 Pipeline Job 的工作負載。若有設定，我們會將此 Pipeline Job 的工作負載部署於提供的 IP 範圍內。否則，此 Pipeline Job 會部署到提供的 VPC 網路下的任何 IP 範圍。範例： \['vertex-ai-ip-range'\]. |
| `pscInterfaceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PscInterfaceConfig`)`` 選填。PipelineJob 的 PSC-I 設定。 |
| `templateUri` | `string` 範本 URI，其來源 `PipelineJob.pipeline_spec`，若為空，將會下載。目前僅支援來自 Vertex Template Registry \& Gallery 的 uri。參考 <https://cloud.google.com/vertex-ai/docs/pipelines/create-pipeline-template>. |
| `templateMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTemplateMetadata`)`` 僅供輸出。Pipeline 範本中繼資料。將填入欄位，若 `PipelineJob.template_uri` 來自支援的範本登錄檔。 |
| `scheduleName` | `string` 僅供輸出。schedule 資源名稱。僅當 Pipeline 是由 Schedule API 建立時才會傳回。 |
| `preflightValidations` | `boolean` 選填。是否在建立作業前進行元件層級驗證。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix epoch 1970-01-01T00:00:00Z 起的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含）（其對應於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的非負秒數小數部分。此欄位是持續時間的奈秒部分，並非 seconds 的替代表示。帶有小數的負秒數值，其 nanos 值仍必須為非負，並依時間向前計數。必須介於 0 與 999,999,999 之間（含）。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態型別值的無序映射。物件包含一列 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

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
| Union field `kind`。值的種類。 `kind` 只能是下列其中之一： ||
| `nullValue` | `null` 代表 JSON `null`. |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（`true` 或 `false` JSON 中的常值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### PipelineJobDetail

| JSON 表示法 |
|---|
| ``` { "pipelineContext": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`) }, "pipelineRunContext": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`) }, "taskDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskDetail`) } ] } ``` |

| 欄位 ||
|---|---|
| `pipelineContext` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`)`` 僅供輸出。管線的上下文。 |
| `pipelineRunContext` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`)`` 僅供輸出。目前 Pipeline 執行的上下文。 |
| `taskDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskDetail`)`` 僅供輸出。管線下各工作的執行階段詳細資料。 |

### Context

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "parentContexts": [ string ], "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 不可變更。Context 的資源名稱。 |
| `displayName` | `string` 使用者提供的 Context 顯示名稱。最多可達 128 個 Unicode 字元。 |
| `etag` | `string` 用於執行一致性讀取-修改-寫入更新的 eTag。若未設定，就會發生盲目的「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 用於組織您 Contexts 且帶有使用者定義中繼資料的標籤。標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字字元、底線與連字號。允許國際字元。一個 Context 最多可關聯 64 個使用者標籤（不包括系統標籤）。一個物件，包含一份清單，清單包含 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Context 的建立時間戳記。使用 RFC 3339，產生的輸出一律會正規化為 Z，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Context 上次更新時的時間戳記。使用 RFC 3339；其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `parentContexts[]` | `string` 僅供輸出。此 Context 的父項 Context 資源名稱清單。一個 Context 最多可有 10 個 parent_contexts。 |
| `schemaTitle` | `string` 描述中繼資料之結構定義的標題。預期結構定義標題與版本會在先前的 Create Schema 呼叫中註冊。且兩者會一起作為唯一識別碼，用來識別本機中繼資料存放區內的結構定義。 |
| `schemaVersion` | `string` 要使用的 schema_name 中結構定義版本。預期結構定義標題與版本已在先前的 Create Schema 呼叫中註冊。且兩者會一起作為唯一識別碼，用來識別本機中繼資料存放區中的結構定義。 |
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Context 的屬性。頂層中繼資料鍵的前導與尾端空格將會被修剪。此欄位的大小不應超過 200KB。 |
| `description` | `string` Context 的說明 |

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
| `taskId` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。系統為該任務產生的 ID。 |
| `parentTaskId` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。若工作位於元件範圍內，則為父工作的 id。若工作位於根層級，則為空。 |
| `taskName` | `string` 僅供輸出。使用者指定的工作名稱，該工作定義於 `pipeline_spec`. |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Task 建立時間。使用 RFC 3339，產生的輸出一律會以 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移量。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Task 開始時間。使用 RFC 3339，產生的輸出一律會以 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移量。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。任務結束時間。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `executorDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskExecutorDetail`)`` 僅供輸出。詳細的執行資訊。 |
| `state` | ``enum (`State`)`` 僅供輸出。任務的狀態。 |
| `execution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Execution`)`` 僅供輸出。工作的執行中繼資料。 |
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。工作執行期間發生的錯誤。僅在工作狀態為 FAILED 或 CANCELLED 時填入。 |
| `pipelineTaskStatus[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskStatus`)`` 僅供輸出。工作狀態的清單。此欄位會記錄工作狀態隨時間演變的歷程。 |
| `inputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`))`` 僅供輸出。工作的執行階段輸入 Artifact。包含清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `outputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`))`` 僅供輸出。工作的執行階段輸出 Artifact。包含清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `taskUniqueName` | `string` 僅供輸出。任務的唯一名稱。此欄位由 rerun pipeline job 使用。Console UI 與 Agent Platform SDK 將支援觸發 pipeline job 重新執行。名稱是將所有父任務的名稱與任務名稱串接而成。例如，若名為「child_task」的任務有父任務「parent_task_1」，且父任務 1 有父任務「parent_task_2」，則任務唯一名稱會是「parent_task_2.parent_task_1.child_task」。 |

### PipelineTaskExecutorDetail

| JSON 表示法 |
|---|
| ``` { // Union field `details` can be only one of the following: "containerDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ContainerDetail`) }, "customJobDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CustomJobDetail`) } // End of list of possible types for union field `details`. } ``` |

| 欄位 ||
|---|---|
| Union field `details`. `details` 只能是下列其中之一： ||
| `containerDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ContainerDetail`)`` 僅供輸出。容器執行器的詳細資訊。 |
| `customJobDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CustomJobDetail`)`` 僅供輸出。自訂作業執行器的詳細資訊。 |

### ContainerDetail

| JSON 表示法 |
|---|
| ``` { "mainJob": string, "preCachingCheckJob": string, "failedMainJobs": [ string ], "failedPreCachingCheckJobs": [ string ] } ``` |

| 欄位 ||
|---|---|
| `mainJob` | `string` 僅供輸出。……的名稱 `CustomJob` 用於主要容器執行。 |
| `preCachingCheckJob` | `string` 僅供輸出。……的名稱 `CustomJob` 用於預先快取檢查容器執行。此工作將可用，若 `PipelineJob.pipeline_spec` 指定 `pre_caching_check` 生命週期事件中的掛鉤。 |
| `failedMainJobs[]` | `string` 僅供輸出。先前失敗者的名稱 `CustomJob` 用於主要容器執行作業。清單會依時間順序包含所有嘗試。 |
| `failedPreCachingCheckJobs[]` | `string` 僅供輸出。先前失敗者的名稱 `CustomJob` 用於預先快取檢查容器執行。此工作將可用，若 `PipelineJob.pipeline_spec` 指定 `pre_caching_check` 生命週期事件中的 hook。清單會依時間順序包含所有嘗試。 |

### CustomJobDetail

| JSON 表示法 |
|---|
| ``` { "job": string, "failedJobs": [ string ] } ``` |

| 欄位 ||
|---|---|
| `job` | `string` 僅供輸出。……的名稱 `CustomJob`. |
| `failedJobs[]` | `string` 僅供輸出。先前失敗者的名稱 `CustomJob`。此清單包含所有嘗試，並依時間順序排列。 |

### Execution

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "state": enum (`State`), "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。Execution 的資源名稱。 |
| `displayName` | `string` 使用者提供的 Execution 顯示名稱。最多可達 128 個 Unicode 字元。 |
| `state` | ``enum (`State`)`` 此 Execution 的狀態。這是 Execution 的屬性，不代表或擷取任何進行中的程序。此屬性由用戶端（例如 Agent Platform Pipelines）管理，且系統不會規定或檢查狀態轉移的有效性。 |
| `etag` | `string` 用於執行一致性讀取-修改-寫入更新的 eTag。若未設定，就會發生盲目的「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 用來組織 Executions 的 labels，內含使用者定義的中繼資料。Label 鍵與值長度不得超過 64 個字元（Unicode codepoints），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 Execution 最多可關聯 64 個使用者 labels（System labels 不列入計算）。一個物件，包含一份下列項目的清單 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Execution 的建立時間戳記。使用 RFC 3339，產生的輸出一律會正規化為 Z，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Execution 上次更新時的時間戳記。使用 RFC 3339；其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `schemaTitle` | `string` 描述中繼資料之結構定義的標題。預期結構定義標題與版本會在先前的 Create Schema 呼叫中註冊。且兩者會一起作為唯一識別碼，用來識別本機中繼資料存放區內的結構定義。 |
| `schemaVersion` | `string` 結構定義的版本，位於 `schema_title` 要使用的。Schema 標題與版本應已在先前的 Create Schema 呼叫中註冊。且兩者會一起作為唯一識別碼，用來識別本地中繼資料存放區中的 schema。 |
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Execution 的屬性。頂層中繼資料鍵的前導與尾端空格將會被修剪。此欄位的大小不應超過 200KB。 |
| `description` | `string` Execution 的說明 |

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
| `code` | `integer` 狀態碼，其應為某個列舉值，屬於 `google.rpc.Code`. |
| `message` | `string` 面向開發人員的錯誤訊息，應以英文表示。任何面向使用者的錯誤訊息都應進行本地化，並傳送於 `google.rpc.Status.details` 欄位，或由用戶端本地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。有一組常見的訊息類型可供 API 使用。包含任意類型欄位的物件。額外欄位 `"@type"` 包含可識別型別的 URI。範例： `{ "id": 1234, "@type": "types.example.com/standard/id" }`. |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 使用由以斜線結尾的前綴及完整限定的類型名稱所組成的 URI 參照，來識別序列化 Protobuf 訊息的類型。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，以及最後一個之後的內容 `/` 必須是該類型以標準形式表示的完整限定名稱，且不含前置點。請勿在這些 URI 參照上寫入 scheme，以免用戶端嘗試聯絡它們。前置字串可為任意值，且 Protobuf 實作預期會直接移除直到最後一個（含）為止的所有內容 `/` 來識別類型。 `type.googleapis.com/` 是某些舊版實作所需的常見預設前置字串。此前置字串並不表示類型的來源，且包含它的 URI 預期不會回應任何請求。所有類型 URL 字串都必須是合法的 URI 參照，並有額外限制（針對文字格式）：參照的內容只能由英數字元、百分比編碼逸出，以及下列集合中的字元組成（不包含外層反引號）： `/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其解除轉義，以避免與現有解析器產生混淆。例如， `type.googleapis.com%2FFoo` 應予以拒絕。在原始設計中，關於 `Any`，曾考慮在這些 type URL 上啟動型別解析服務，但 Protobuf 從未實作這類服務，且認為聯絡這些 URL 會造成問題並可能引發安全性問題。請勿嘗試聯絡 type URL。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 存放由 type_url 所描述之類型的 Protobuf 序列化資料。base64 編碼的字串。 |

### PipelineTaskStatus

| JSON 表示法 |
|---|
| ``` { "updateTime": string, "state": enum (`State`), "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) } } ``` |

| 欄位 ||
|---|---|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此狀態的更新時間。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `state` | ``enum (`State`)`` 僅供輸出。任務的狀態。 |
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。在該狀態期間發生的錯誤。當狀態為任何非最終狀態（PENDING/RUNNING/CANCELLING）或 FAILED 狀態時，可能會設定此欄位。若狀態為 FAILED，此處的錯誤即為最終錯誤，且不會重試。若狀態為非最終狀態，此錯誤表示系統錯誤正在重試。 |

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
| `artifacts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Artifact`)`` 僅供輸出。構件中繼資料的清單。 |

### Artifact

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "uri": string, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "state": enum (`State`), "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。Artifact 的資源名稱。 |
| `displayName` | `string` 使用者提供的 Artifact 顯示名稱。最多可達 128 個 Unicode 字元。 |
| `uri` | `string` 構件檔案的統一資源識別碼。若沒有實際的構件檔案，則可能為空。 |
| `etag` | `string` 用於執行一致性讀取-修改-寫入更新的 eTag。若未設定，就會發生盲目的「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 具使用者定義中繼資料、用來組織您 Artifacts 的標籤。標籤鍵與值長度不得超過 64 個字元（Unicode 字碼點），只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。單一 Artifact 最多可關聯 64 個使用者標籤（系統標籤除外）。包含一份清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Artifact 的建立時間戳記。使用 RFC 3339，產生的輸出一律會正規化為 Z，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Artifact 上次更新時的時間戳記。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的時區位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `state` | ``enum (`State`)`` 這個 Artifact 的狀態。這是 Artifact 的屬性，不代表也不涵蓋任何進行中的流程。此屬性由用戶端（例如 Agent Platform Pipelines）管理，系統不會規定或檢查狀態轉換的有效性。 |
| `schemaTitle` | `string` 描述中繼資料之結構定義的標題。預期結構定義標題與版本會在先前的 Create Schema 呼叫中註冊。且兩者會一起作為唯一識別碼，用來識別本機中繼資料存放區內的結構定義。 |
| `schemaVersion` | `string` 要使用的 schema_name 中結構定義版本。預期結構定義標題與版本已在先前的 Create Schema 呼叫中註冊。且兩者會一起作為唯一識別碼，用來識別本機中繼資料存放區中的結構定義。 |
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Artifact 的屬性。頂層中繼資料鍵的前導與尾端空格將會被修剪。此欄位的大小不應超過 200KB。 |
| `description` | `string` Artifact 的說明 |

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
| `parameters (deprecated)` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Value_1`))`` > [!WARNING] > 此項目已淘汰！已淘汰。請使用 `RuntimeConfig.parameter_values` 改為。PipelineJob 的執行階段參數。這些參數將傳入 `PipelineJob.pipeline_spec` 在執行階段取代預留位置。此欄位由使用所建置的管線所使用 `PipelineJob.pipeline_spec.schema_version` 2.0.0 或更低版本，例如使用 Kubeflow Pipelines SDK 1.8 或更低版本建構的管線。包含一份清單的物件，清單包含 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `gcsOutputDirectory` | `string` 必填。Cloud Storage bucket 中的路徑，將被視為管線的根輸出目錄。系統會用它來產生輸出構件的路徑。構件路徑會以子路徑模式產生 `{job_id}/{task_id}/{output_key}` 在指定的輸出目錄下。此 pipeline 中指定的服務帳戶必須具有 `storage.objects.get` 與 `storage.objects.create` 此 bucket 的權限。 |
| `parameterValues` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` PipelineJob 的執行階段參數。這些參數將傳入 `PipelineJob.pipeline_spec` 在執行階段取代預留位置。此欄位由使用所建置的管線所使用 `PipelineJob.pipeline_spec.schema_version` 2.1.0，例如使用 Kubeflow Pipelines SDK 1.9 或更高版本以及 v2 DSL 建置的管線。包含清單的物件，清單包含 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `failurePolicy` | ``enum (`PipelineFailurePolicy`)`` 表示管線的失敗政策。目前，管線的預設是管線會繼續執行，直到沒有其他工作可執行，又稱為 PIPELINE_FAILURE_POLICY_FAIL_SLOW。然而，如果將管線設為 PIPELINE_FAILURE_POLICY_FAIL_FAST，當有工作失敗時，它會停止排程任何新工作。任何已排程的工作都會繼續執行至完成。 |
| `inputArtifacts` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.InputArtifact`))`` PipelineJob 的執行階段構件。鍵會是輸入構件名稱，而值會是其中一個 InputArtifact。包含清單的物件： `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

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
| Union field `value`. `value` 只能是下列其中之一： ||
| `intValue` | `string (https://developers.google.com/discovery/v1/type-format format)` 整數值。 |
| `doubleValue` | `number` double 值。 |
| `stringValue` | `string` 字串值。 |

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
| Union field `kind`. `kind` 只能是下列其中之一： ||
| `artifactId` | `string` 來自 MLMD 的 Artifact resource id。其為 artifact resource name 的最後一部分： `projects/{project}/locations/{location}/metadataStores/default/artifacts/{artifact_id}`。構件必須留在與 pipeline 相同的專案、位置和預設中繼資料存放區內。 |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源之 Cloud KMS 金鑰的資源名稱。Cloud KMS 金鑰必須與資源位於相同區域。其格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`. |

### PscInterfaceConfig

| JSON 表示法 |
|---|
| ``` { "networkAttachment": string, "dnsPeeringConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.DnsPeeringConfig`) } ] } ``` |

| 欄位 ||
|---|---|
| `networkAttachment` | `string` 選填。Compute Engine 的名稱 [網路連結](https://cloud.google.com/vpc/docs/about-network-attachments) 在區域與使用者專案內附加至資源。若要指定此欄位，您必須已經 [已建立 network attachment](https://cloud.google.com/vpc/docs/create-manage-network-attachments#create-network-attachments)。此欄位僅用於使用 PSC-I 的資源。 |
| `dnsPeeringConfigs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.DnsPeeringConfig`)`` 選填。DNS 對等互連設定。指定時，Agent Platform 會嘗試在租戶專案 VPC 中設定 DNS 對等互連區域，以使用目標網路的 Cloud DNS 解析指定的網域。使用者必須在目標專案上，將 dns.peer 角色授予 Agent Platform Service Agent。 |

### DnsPeeringConfig

| JSON 表示法 |
|---|
| ``` { "domain": string, "targetProject": string, "targetNetwork": string } ``` |

| 欄位 ||
|---|---|
| `domain` | `string` 必填。要對等互連之區域的 DNS 名稱尾碼，例如「my-internal-domain.corp.」。必須以句點結尾。 |
| `targetProject` | `string` 必填。託管包含「domain」的 Cloud DNS 受管理區域的專案 ID。Agent Platform Service Agent 需要此專案的 dns.peer 角色。 |
| `targetNetwork` | `string` 必填。target_project 中的 VPC 網路名稱，其中由 'domain' 指定的 DNS 區域是可見的。 |

### PipelineTemplateMetadata

| JSON 表示法 |
|---|
| ``` { "version": string } ``` |

| 欄位 ||
|---|---|
| `version` | `string` artifact registry 中的 version_name。將一律顯示於輸出中，若 `PipelineJob.template_uri` 來自支援的範本登錄檔。格式為「sha256:abcdef123456...」。 |

### CreateNotebookExecutionJobRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "notebookExecutionJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`) }, "notebookExecutionJobId": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。用來建立 NotebookExecutionJob 的 Location 資源名稱。格式： `projects/{project}/locations/{location}` |
| `notebookExecutionJob` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`)`` 必填。要建立的 NotebookExecutionJob。 |
| `notebookExecutionJobId` | `string` 選填。使用者為 NotebookExecutionJob 指定的 ID。 |

### NotebookExecutionJob

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "executionTimeout": string, "scheduleResourceName": string, "jobState": enum (`JobState`), "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "kernelName": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, // Union field `notebook_source` can be only one of the following: "dataformRepositorySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`) }, "gcsNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`) }, "directNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`) } // End of list of possible types for union field `notebook_source`. // Union field `environment_spec` can be only one of the following: "notebookRuntimeTemplateResourceName": string, "customEnvironmentSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`) } // End of list of possible types for union field `environment_spec`. // Union field `execution_sink` can be only one of the following: "gcsOutputUri": string // End of list of possible types for union field `execution_sink`. // Union field `execution_identity` can be only one of the following: "executionUser": string, "serviceAccount": string // End of list of possible types for union field `execution_identity`. // Union field `runtime_environment` can be only one of the following: "workbenchRuntime": { object (`WorkbenchRuntime`) } // End of list of possible types for union field `runtime_environment`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。此 NotebookExecutionJob 的資源名稱。格式： `projects/{project_id}/locations/{location}/notebookExecutionJobs/{job_id}` |
| `displayName` | `string` NotebookExecutionJob 的顯示名稱。名稱長度最多可達 128 個字元，且可包含任何 UTF-8 字元。 |
| `executionTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 執行作業的最長執行時間，以秒為單位（預設 86400s / 24 hrs）。以秒為單位的持續時間，最多可包含九個小數位數，結尾為「`s`」。範例： `"3.5s"`. |
| `scheduleResourceName` | `string` 若此作業是由 Schedule 觸發，則為該 Schedule 資源名稱。格式： `projects/{project_id}/locations/{location}/schedules/{schedule_id}` |
| `jobState` | ``enum (`JobState`)`` 僅供輸出。NotebookExecutionJob 的狀態。 |
| `status` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。當 NotebookExecutionJob 完成時填入。筆記本執行期間發生錯誤時，會填入錯誤詳細資料。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 的建立時間戳記。使用 RFC 3339，產生的輸出一律會正規化為 Z，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 最近一次更新的時間戳記。使用 RFC 3339，其中產生的輸出一律會是 Z-normalized，並使用 0、3、6 或 9 個小數位數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `labels` | `map (key: string, value: string)` 用於組織 NotebookExecutionJobs 且含有使用者定義中繼資料的標籤。標籤鍵與值長度不得超過 64 個字元（Unicode 碼點），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。請參閱 <https://goo.gl/xmQnxf> 如需更多資訊與標籤範例。系統保留的標籤鍵會加上「aiplatform.googleapis.com/」前置字串，且不可變更。一個物件，包含一份清單，內容為 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `kernelName` | `string` 在 Notebook 執行期間要使用的核心名稱。若未設定，則使用預設核心。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` notebook 執行工作的客戶管理加密金鑰規格。此欄位會自動填入，若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookRuntimeTemplate` 具有加密規格。 |
| Union field `notebook_source`。輸入筆記本。 `notebook_source` 只能是下列其中之一： ||
| `dataformRepositorySource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`)`` 指向單一檔案 Notebook 儲存庫的 Dataform Repository。 |
| `gcsNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`)`` 指向 ipynb 檔案的 Cloud Storage url。格式： `gs://bucket/notebook_file.ipynb` |
| `directNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`)`` 輸入 notebook 檔案的內容。 |
| Union field `environment_spec`。用於執行工作的運算設定。 `environment_spec` 只能是下列其中之一： ||
| `notebookRuntimeTemplateResourceName` | `string` 作為運算設定來源的 NotebookRuntimeTemplate。 |
| `customEnvironmentSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`)`` 執行作業的自訂運算設定。 |
| Union field `execution_sink`。儲存 Notebook 執行結果的位置。 `execution_sink` 只能是下列其中之一： ||
| `gcsOutputUri` | `string` 要將結果上傳至的 Cloud Storage 位置。格式： `gs://bucket-name` |
| Union field `execution_identity`. 執行時要採用的身分。 `execution_identity` 只能是下列其中之一： ||
| `executionUser` | `string` 用來執行 execution 的使用者電子郵件。僅支援 Colab 執行階段。|
| `serviceAccount` | `string` 用來執行該執行作業的服務帳戶。 |
| Union field `runtime_environment`。筆記本執行作業的執行階段環境。若未指定，則使用 Colab 的預設執行階段。 `runtime_environment` 只能是下列其中之一： ||
| `workbenchRuntime` | ``object (`WorkbenchRuntime`)`` 要用於 Notebook 執行作業的 Workbench 執行階段設定。 |

### DataformRepositorySource

| JSON 表示法 |
|---|
| ``` { "dataformRepositoryResourceName": string, "commitSha": string } ``` |

| 欄位 ||
|---|---|
| `dataformRepositoryResourceName` | `string` Dataform Repository 的資源名稱。格式： `projects/{project_id}/locations/{location}/repositories/{repository_id}` |
| `commitSha` | `string` 用來讀取存放庫的 commit SHA。若未設定，將在 HEAD 讀取檔案。 |

### GcsNotebookSource

| JSON 表示法 |
|---|
| ``` { "uri": string, "generation": string } ``` |

| 欄位 ||
|---|---|
| `uri` | `string` 指向 ipynb 檔案的 Cloud Storage uri。格式： `gs://bucket/notebook_file.ipynb` |
| `generation` | `string` 要讀取的 Cloud Storage 物件版本。若未設定，則會讀取物件的目前版本。請參閱 <https://cloud.google.com/storage/docs/metadata#generation-number>. |

### DirectNotebookSource

| JSON 表示法 |
|---|
| ``` { "content": string } ``` |

| 欄位 ||
|---|---|
| `content` | `string (https://developers.google.com/discovery/v1/type-format format)` 輸入 notebook 檔案的 base64 編碼內容。base64 編碼字串。 |

### CustomEnvironmentSpec

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`) }, "persistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`) } } ``` |

| 欄位 ||
|---|---|
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`)`` 執行作業的單一機器規格。 |
| `persistentDiskSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`)`` 要為執行作業附加的永久磁碟規格。 |
| `networkSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`)`` 要用於執行工作的網路設定。 |

### MachineSpec

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`) } } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 不可變更。機器的類型。請參閱 [支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types) 請參閱 [支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `DeployedModel` 此欄位為選填，且預設值為 `n1-standard-2`。對於 `BatchPredictionJob` 或做為 `WorkerPoolSpec` 此欄位為必填。 |
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可附加至機器的加速器類型，依照 `accelerator_count`. |
| `acceleratorCount` | `integer` 要附加至機器的加速器數量。對於加速器最佳化機型（<https://cloud.google.com/compute/docs/accelerator-optimized-machines>, 可以將具有 N 個 GPU 的機器的 accelerator_count 設為 1 到 N。若 accelerator_count 小於或等於 N / 2，Vertex 會將模型的副本共同排程到同一部 VM 以節省成本。例如，若機器類型為 a3-highgpu-8g（具有 8 個 H100 GPU），可以將 accelerator_count 設為 1 到 8。若 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型副本共同排程到同一部 VM 以節省成本。共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給 VM 上的副本。例如，可以預期在 8-GPU VM 中請求 2 個 GPU 的共同排程副本，將獲得該 VM 25% 的 CPU、記憶體與儲存空間。請注意，此功能不相容於 \[multihost_gpu_node_count\]\[\]。設定 multihost_gpu_node_count 時，將不會啟用共同排程。 |
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定時，請求的加速器會分割成較小的 GPU 分割區。例如，若請求為 8 個 NVIDIA A100 GPU，且 gpu_partition_size="1g.10gb"，服務會建立 8 * 7 = 56 個分割後的 MIG 執行個體。分割區大小必須是請求的加速器所支援的值。請參閱 [Nvidia GPU 分割](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions) 以取得可用的分割區大小。若設定，accelerator_count 應設為 1。|
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 可用的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。 |
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何取用預留項目的設定。 |

### ReservationAffinity

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| 欄位 ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預留項目親和性類型。 |
| `key` | `string` 選填。對應至預留資源的標籤鍵。若要依名稱將目標設為 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 作為鍵，並將您的預留項目名稱指定為其值。 |
| `values[]` | `string` 選填。對應至預留資源的標籤值。此必須是預留或預留區塊的完整資源名稱。 |

### PersistentDiskSpec

| JSON 表示法 |
|---|
| ``` { "diskType": string, "diskSizeGb": string } ``` |

| 欄位 ||
|---|---|
| `diskType` | `string` 磁碟類型（預設為「pd-standard」）。有效值：「pd-ssd」（Persistent Disk 固態硬碟） 「pd-standard」（Persistent Disk 硬碟機） 「pd-balanced」（平衡型 Persistent Disk） 「pd-extreme」（極致型 Persistent Disk） |
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 磁碟大小（以 GB 為單位，預設為 100GB）。 |

### NetworkSpec

| JSON 表示法 |
|---|
| ``` { "enableInternetAccess": boolean, "network": string, "subnetwork": string } ``` |

| 欄位 ||
|---|---|
| `enableInternetAccess` | `boolean` 是否啟用公用網際網路存取。預設為 false。 |
| `network` | `string` Google Compute Engine 的完整名稱 [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) |
| `subnetwork` | `string` 此執行個體所在子網路的名稱。格式： `projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 到 +315,576,000,000（含）之間。附註：這些界限的計算方式為：60 秒/分 \* 60 分/小時 \* 24 小時/日 \* 365.25 日/年 \* 10000 年 |
| `nanos` | `integer` 時間範圍中以奈秒解析度表示、帶正負號的秒數分數。小於一秒的持續時間會以 0 表示 `seconds` 欄位，以及正或負的 `nanos` 欄位。對於一秒或更長的持續時間，非零值用於 `nanos` 欄位必須與該 `seconds` 欄位。必須介於 -999,999,999 到 +999,999,999（含）之間。 |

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
| `scheduledRunTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 根據使用者指定排程的預定執行時間。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的時區位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `runResponse` | `string` 排程執行的回應。 |

### 工具註解

破壞性提示：❌ \| 冪等提示：✅ \| 唯讀提示：✅ \| 開放世界提示：❌