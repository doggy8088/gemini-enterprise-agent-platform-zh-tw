---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/update_notebook_execution_schedule"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `update_notebook_execution_schedule`

使用此工具更新啟用中或已暫停的 notebook 執行排程。格式：'projects/{project_id}/locations/{region}/schedules/{schedule_id}'。重要：{region} 請使用目前上下文中指定的區域。若未指定區域，請提示使用者提供一個。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `update_notebook_execution_schedule` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "update_notebook_execution_schedule", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`ScheduleService.UpdateSchedule` 的請求訊息。

### UpdateScheduleRequest

| JSON 表示法 |
|---|
| ``` { "schedule": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Schedule`) }, "updateMask": string } ``` |

| 欄位 ||
|---|---|
| `schedule` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Schedule`)`` 必填。要取代伺服器上資源的 Schedule。將套用下列限制：- 無法變更已排程的請求類型。- 非空的欄位無法取消設定。- 若指定 output_only 欄位，將會忽略。 |
| `updateMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩適用於該資源。請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。這是以半形逗號分隔的完整欄位名稱清單。範例：`"user.displayName,photo"`。 |

### Schedule

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "startTime": string, "endTime": string, "maxRunCount": string, "startedRunCount": string, "state": enum (`State`), "createTime": string, "updateTime": string, "nextRunTime": string, "lastPauseTime": string, "lastResumeTime": string, "maxConcurrentRunCount": string, "maxConcurrentActiveRunCount": string, "allowQueueing": boolean, "catchUp": boolean, "lastScheduledRunResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RunResponse`) }, // Union field `time_specification` can be only one of the following: "cron": string // End of list of possible types for union field `time_specification`. // Union field `request` can be only one of the following: "createPipelineJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CreatePipelineJobRequest`) }, "createNotebookExecutionJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CreateNotebookExecutionJobRequest`) } // End of list of possible types for union field `request`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 不可變更。Schedule 的資源名稱。 |
| `displayName` | `string` 必填。使用者提供的 Schedule 名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。可排程首次執行的起始時間戳記。若未指定，預設為 Schedule 的建立時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。此後不再排程新執行的時間戳記。若有指定，當到達 end_time 或 scheduled_run_count \>= max_run_count 時，排程即完成。若未指定，新的執行會持續排程，直到此 Schedule 暫停或刪除為止。已排程的執行仍可執行至完成。若未指定，則不設定。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `maxRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。排程的執行次數上限。若有指定，當 started_run_count \>= max_run_count 或到達 end_time 時，排程即完成。若未指定，新的執行會持續排程，直到此 Schedule 暫停或刪除為止。已排程的執行仍可執行至完成。若未指定，則不設定。 |
| `startedRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此排程已啟動的執行次數。 |
| `state` | ``enum (`State`)`` 僅供輸出。此 Schedule 的狀態。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 的更新時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `nextRunTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 應排程下一次執行的時間戳記。next_run_time 位於過去，表示執行落後於排程啟動。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `lastPauseTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 上次暫停的時間戳記。若從未暫停，則不設定。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `lastResumeTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 上次恢復的時間戳記。若從未從暫停狀態恢復，則不設定。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `maxConcurrentRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。此 Schedule 可同時啟動的執行次數上限。此上限適用於啟動排程請求，而非請求所建立的作業／工作執行（如適用）。 |
| `maxConcurrentActiveRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。指定此 Schedule 可同時執行的作用中執行次數上限。此欄位限制可同時處於非最終狀態的執行次數。目前此欄位僅支援 CreatePipelineJobRequest 類型的請求。 |
| `allowQueueing` | `boolean` 選填。達到 max_concurrent_runs 上限時，新的排程執行是否可排入佇列。若設為 true，新的執行會排入佇列，而非略過。預設為 false。 |
| `catchUp` | `boolean` 僅供輸出。從 PAUSED 狀態恢復排程時，是否補排錯過的執行。若設為 true，系統會排程所有錯過的執行。補排完成後，才會排程新的執行。預設為 false。 |
| `lastScheduledRunResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RunResponse`)`` 僅供輸出。上次排程執行的回應。此回應適用於啟動排程請求，而非請求所建立的作業／工作執行（如適用）。若尚未排程任何執行，則不設定。 |
| Union field `time_specification`. Required. The time specification to launch scheduled runs. `time_specification` can be only one of the following: ||
| `cron` | `string` 用於啟動排程執行的 Cron 排程（<https://en.wikipedia.org/wiki/Cron>）。如要明確設定 cron 排程的時區，請在 cron 排程中加入前置字元："CRON_TZ=${IANA_TIME_ZONE}" 或 "TZ=${IANA_TIME_ZONE}"。${IANA_TIME_ZONE} 只能是 IANA 時區資料庫中的有效字串。舉例來說："CRON_TZ=America/New_York 1 \* \* \* \*" 或 "TZ=America/New_York 1 \* \* \* \*"。 |
| Union field `request`. Required. The API request template to launch the scheduled runs. User-specified ID is not supported in the request template. `request` can be only one of the following: ||
| `createPipelineJobRequest` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CreatePipelineJobRequest`)`` `PipelineService.CreatePipelineJob` 的請求。CreatePipelineJobRequest.parent 欄位為必填（格式：projects/{project}/locations/{location}）。 |
| `createNotebookExecutionJobRequest` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CreateNotebookExecutionJobRequest`)`` `NotebookService.CreateNotebookExecutionJob` 的請求。 |

### CreatePipelineJobRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "pipelineJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJob`) }, "pipelineJobId": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要建立 PipelineJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `pipelineJob` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJob`)`` 必填。要建立的 PipelineJob。 |
| `pipelineJobId` | `string` 要供 PipelineJob 使用的 ID，將成為 PipelineJob 名稱的最後一個組成部分。若未提供，系統會自動產生 ID。此值應少於 128 個字元，有效字元為 `/[a-z][0-9]-/`。 |

### PipelineJob

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "pipelineSpec": { object }, "state": enum (`PipelineState`), "jobDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJobDetail`) }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "labels": { string: string, ... }, "runtimeConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RuntimeConfig`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "serviceAccount": string, "network": string, "reservedIpRanges": [ string ], "pscInterfaceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PscInterfaceConfig`) }, "templateUri": string, "templateMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTemplateMetadata`) }, "scheduleName": string, "preflightValidations": boolean } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。PipelineJob 的資源名稱。 |
| `displayName` | `string` Pipeline 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管道建立時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管道開始時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管道結束時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 PipelineJob 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `pipelineSpec` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 管道的編譯定義，以 `JSON` 物件表示。定義管道的結構，包含其元件、工作與參數。此規格是透過使用 `Python` 編譯以 `Kubeflow Pipelines SDK` 定義的管道函式所產生。 |
| `state` | ``enum (`PipelineState`)`` 僅供輸出。工作的詳細狀態。 |
| `jobDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJobDetail`)`` 僅供輸出。管道執行的詳細資料。清單檢視中不提供。 |
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。管道執行期間發生的錯誤。僅在管道狀態為 FAILED 或 CANCELLED 時填入。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理 PipelineJob。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。請注意，Agent Platform Pipelines 有一些保留的標籤鍵。- `vertex-ai-pipelines-run-billing-id`：使用者設定的值將會遭到覆寫。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `runtimeConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RuntimeConfig`)`` 管道的執行階段設定。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` pipelineJob 的客戶代管加密金鑰規格。若有設定，此 PipelineJob 及其所有子資源都會受到此金鑰保護。 |
| `serviceAccount` | `string` 管道工作負載執行時所用的服務帳戶。若未指定，將使用專案中的 Compute Engine 預設服務帳戶。請參閱 <https://cloud.google.com/compute/docs/access/service-accounts#default_service_account>。啟動管道的使用者必須具備此服務帳戶的 `iam.serviceAccounts.actAs` 權限。 |
| `network` | `string` 要與 Pipeline Job 工作負載建立對等的 Compute Engine [網路](https://docs.cloud.google.com/compute/docs/networks-and-firewalls#networks) 全名。例如 `projects/12345/global/networks/myVPC`。[Format](https://docs.cloud.google.com/compute/docs/reference/rest/v1/networks/insert) 的格式為 `projects/{project}/global/networks/{network}`。其中 {project} 是專案編號，例如 `12345`；{network} 則是網路名稱。網路必須已設定私人服務存取。Pipeline job 會將網路設定套用至正在啟動的 Google Cloud 資源（若有套用），例如 Agent Platform Training 或 Dataflow 工作。若未指定，工作負載不會與任何網路建立對等。 |
| `reservedIpRanges[]` | `string` 可用於此 Pipeline Job 工作負載的 VPC 網路下預留 IP 範圍名稱清單。若有設定，我們會在提供的 IP 範圍內部署 Pipeline Job 的工作負載。否則，工作會部署至所提供 VPC 網路下的任何 IP 範圍。Example: \['vertex-ai-ip-range'\]. |
| `pscInterfaceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PscInterfaceConfig`)`` 選填。PipelineJob 的 PSC-I 設定。 |
| `templateUri` | `string` 若 `PipelineJob.pipeline_spec` 為空，會從此處下載範本的範本 URI。目前僅支援來自 Vertex Template Registry \& Gallery 的 URI。請參閱 <https://cloud.google.com/vertex-ai/docs/pipelines/create-pipeline-template>。 |
| `templateMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTemplateMetadata`)`` 僅供輸出。Pipeline template metadata.如果 `PipelineJob.template_uri` 來自支援的範本登錄，系統會填入相關欄位。 |
| `scheduleName` | `string` 僅供輸出。排程資源名稱。僅在 Pipeline 由 Schedule API 建立時傳回。 |
| `preflightValidations` | `boolean` 選填。是否在建立工作前執行元件層級驗證。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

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
| Union field `kind`. The kind of value. `kind` can be only one of the following: ||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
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
| `pipelineContext` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`)`` 僅供輸出。管道的上下文。 |
| `pipelineRunContext` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`)`` 僅供輸出。目前管道執行的上下文。 |
| `taskDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskDetail`)`` 僅供輸出。管道下工作的執行階段詳細資料。 |

### Context

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "parentContexts": [ string ], "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 不可變更。Context 的資源名稱。 |
| `displayName` | `string` 使用者提供的 Context 顯示名稱。長度最多可為 128 個 Unicode 字元。 |
| `etag` | `string` 用於執行一致讀取-修改-寫入更新的 eTag。若未設定，會進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的 Contexts。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 Context 最多可關聯 64 個使用者標籤（系統標籤除外）。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Context 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Context 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `parentContexts[]` | `string` 僅供輸出。此 Context 的父系 Context 資源名稱清單。一個 Context 最多可有 10 個 parent_contexts。 |
| `schemaTitle` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `schemaVersion` | `string` 要使用的 schema_name 中結構描述版本。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Context 的屬性。頂層中繼資料索引鍵的前後空格將會被修剪。此欄位的容量不得超過 200KB。 |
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
| `taskId` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。系統產生的工作 ID。 |
| `parentTaskId` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。若工作位於元件範圍內，父工作的 ID。若工作位於根層級，則為空。 |
| `taskName` | `string` 僅供輸出。在 `pipeline_spec` 中定義的工作的使用者指定名稱。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作建立時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作開始時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作結束時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `executorDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskExecutorDetail`)`` 僅供輸出。The detailed execution info. |
| `state` | ``enum (`State`)`` 僅供輸出。工作狀態。 |
| `execution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Execution`)`` 僅供輸出。工作的執行中繼資料。 |
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。工作執行期間發生的錯誤。僅在工作狀態為 FAILED 或 CANCELLED 時填入。 |
| `pipelineTaskStatus[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskStatus`)`` 僅供輸出。工作狀態清單。此欄位會記錄工作狀態隨時間的變化。 |
| `inputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`))`` 僅供輸出。工作的執行階段輸入成品。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `outputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`))`` 僅供輸出。工作的執行階段輸出成品。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `taskUniqueName` | `string` 僅供輸出。工作的唯一名稱。此欄位用於重新執行管道工作。Console UI 與 Agent Platform SDK 將支援觸發管道工作重新執行。此名稱是將所有父工作名稱與工作名稱串連而成。舉例來說，如果名為 "child_task" 的工作有父工作 "parent_task_1"，而 parent task 1 的父工作為 "parent_task_2"，則工作唯一名稱為 "parent_task_2.parent_task_1.child_task"。 |

### PipelineTaskExecutorDetail

| JSON 表示法 |
|---|
| ``` { // Union field `details` can be only one of the following: "containerDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ContainerDetail`) }, "customJobDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CustomJobDetail`) } // End of list of possible types for union field `details`. } ``` |

| 欄位 ||
|---|---|
| Union field `details`. `details` can be only one of the following: ||
| `containerDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ContainerDetail`)`` 僅供輸出。容器執行器的詳細資訊。 |
| `customJobDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CustomJobDetail`)`` 僅供輸出。自訂工作執行器的詳細資訊。 |

### ContainerDetail

| JSON 表示法 |
|---|
| ``` { "mainJob": string, "preCachingCheckJob": string, "failedMainJobs": [ string ], "failedPreCachingCheckJobs": [ string ] } ``` |

| 欄位 ||
|---|---|
| `mainJob` | `string` 僅供輸出。主要容器執行的 `CustomJob` 名稱。 |
| `preCachingCheckJob` | `string` 僅供輸出。預先快取檢查容器執行的 `CustomJob` 名稱。如果 `PipelineJob.pipeline_spec` 在生命週期事件中指定了 `pre_caching_check` 掛鉤，此工作即可使用。 |
| `failedMainJobs[]` | `string` 僅供輸出。先前失敗的主要容器執行 `CustomJob` 的名稱。清單包含所有嘗試，依時間先後順序排列。 |
| `failedPreCachingCheckJobs[]` | `string` 僅供輸出。先前失敗的預先快取檢查容器執行 `CustomJob` 的名稱。如果 `PipelineJob.pipeline_spec` 在生命週期事件中指定了 `pre_caching_check` 掛鉤，此工作即可使用。清單包含所有嘗試，依時間先後順序排列。 |

### CustomJobDetail

| JSON 表示法 |
|---|
| ``` { "job": string, "failedJobs": [ string ] } ``` |

| 欄位 ||
|---|---|
| `job` | `string` 僅供輸出。`CustomJob` 的名稱。 |
| `failedJobs[]` | `string` 僅供輸出。先前失敗的 `CustomJob` 名稱。清單包含所有嘗試，依時間先後順序排列。 |

### Execution

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "state": enum (`State`), "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。Execution 的資源名稱。 |
| `displayName` | `string` 使用者提供的 Execution 顯示名稱。長度最多可為 128 個 Unicode 字元。 |
| `state` | ``enum (`State`)`` 此 Execution 的狀態。這是 Execution 的屬性，不代表或記錄任何進行中的程序。此屬性由用戶端（例如 Agent Platform Pipelines）管理，系統不會規定或檢查狀態轉換的有效性。 |
| `etag` | `string` 用於執行一致讀取-修改-寫入更新的 eTag。若未設定，會進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的 Executions。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 Execution 最多可關聯 64 個使用者標籤（系統標籤除外）。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Execution 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Execution 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `schemaTitle` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `schemaVersion` | `string` 要使用的 `schema_title` 中結構描述版本。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Execution 的屬性。頂層中繼資料索引鍵的前後空格將會被修剪。此欄位的容量不得超過 200KB。 |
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
| `code` | `integer` 狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string` 面向開發人員的錯誤訊息，應以英文撰寫。任何面向使用者的錯誤訊息都應本地化，並在 `google.rpc.Status.details` 欄位中傳送，或由用戶端本地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 可識別已序列化 Protobuf 訊息的類型，使用由以斜線結尾的前置字元與完整類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型的標準形式完整名稱，不含前導點。請勿在這些 URI 參照上撰寫配置，以免用戶端嘗試連繫這些參照。前置字元是任意的，Protobuf 實作應直接去除最後一個 `/` 之前的所有內容（包含該斜線）以識別類型。`type.googleapis.com/` 是某些舊版實作要求的常見預設前置字元。此前置字元並不表示類型的來源，且含有此前置字元的 URI 不應回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言），參照內容只能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原逸出，以免與現有剖析器混淆。舉例來說，`type.googleapis.com%2FFoo` 應予以拒絕。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作此服務，且認為連繫這些網址有問題並可能造成安全性問題。請勿嘗試連繫類型網址。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述之類型的 Protobuf 序列化內容。Base64 編碼的字串。 |

### PipelineTaskStatus

| JSON 表示法 |
|---|
| ``` { "updateTime": string, "state": enum (`State`), "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) } } ``` |

| 欄位 ||
|---|---|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此狀態的更新時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `state` | ``enum (`State`)`` 僅供輸出。工作的狀態。 |
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。此狀態期間發生的錯誤。當狀態為任何非最終狀態 (PENDING/RUNNING/CANCELLING) 或 FAILED 狀態時，可能會設定此欄位。如果狀態為 FAILED，此處的錯誤是最終錯誤，不會重試。如果狀態為非最終狀態，該錯誤表示正在重試的系統錯誤。 |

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
| `artifacts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Artifact`)`` 僅供輸出。成品中繼資料清單。 |

### Artifact

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "uri": string, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "state": enum (`State`), "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。Artifact 的資源名稱。 |
| `displayName` | `string` 使用者提供的 Artifact 顯示名稱。長度最多可為 128 個 Unicode 字元。 |
| `uri` | `string` 成品檔案的統一資源識別碼。若無實際成品檔案，此欄位可能為空。 |
| `etag` | `string` 用於執行一致讀取-修改-寫入更新的 eTag。若未設定，會進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的 Artifacts。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 Artifact 最多可關聯 64 個使用者標籤（系統標籤除外）。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Artifact 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Artifact 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `state` | ``enum (`State`)`` 此 Artifact 的狀態。這是 Artifact 的屬性，不代表或記錄任何進行中的程序。此屬性由用戶端（例如 Agent Platform Pipelines）管理，系統不會規定或檢查狀態轉換的有效性。 |
| `schemaTitle` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `schemaVersion` | `string` 要使用的 schema_name 中結構描述版本。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Artifact 的屬性。頂層中繼資料索引鍵的前後空格將會被修剪。此欄位的容量不得超過 200KB。 |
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
| `parameters (deprecated)` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Value_1`))`` > [!WARNING] > 此項目已淘汰！已淘汰。請改用 `RuntimeConfig.parameter_values`。PipelineJob 的執行階段參數。這些參數會在執行階段傳入 `PipelineJob.pipeline_spec`，以取代其中的預留位置。此欄位適用於使用 `PipelineJob.pipeline_spec.schema_version` 2.0.0 以下版本建置的管道，例如使用 Kubeflow Pipelines SDK 1.8 以下版本建置的管道。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `gcsOutputDirectory` | `string` 必填。Cloud Storage 值區中的路徑，系統會將其視為管道的根輸出目錄。系統會使用此路徑產生輸出成品的路徑。成品路徑會在指定的輸出目錄下，以子路徑模式 `{job_id}/{task_id}/{output_key}` 產生。此管道中指定的服務帳戶必須具備此值區的 `storage.objects.get` 與 `storage.objects.create` 權限。 |
| `parameterValues` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` PipelineJob 的執行階段參數。這些參數會在執行階段傳入 `PipelineJob.pipeline_spec`，以取代其中的預留位置。此欄位適用於使用 `PipelineJob.pipeline_spec.schema_version` 2.1.0 建置的管道，例如使用 Kubeflow Pipelines SDK 1.9 以上版本與 v2 DSL 建置的管道。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `failurePolicy` | ``enum (`PipelineFailurePolicy`)`` 代表管道的失敗政策。目前管道的預設行為是持續執行，直到沒有更多工作可以執行為止，也就是 PIPELINE_FAILURE_POLICY_FAIL_SLOW。不過，如果管道設為 PIPELINE_FAILURE_POLICY_FAIL_FAST，當有工作失敗時，管道會停止排程任何新工作。已排程的工作會繼續執行至完成。 |
| `inputArtifacts` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.InputArtifact`))`` PipelineJob 的執行階段成品。索引鍵為輸入成品名稱，值則是其中一個 InputArtifact。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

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
| Union field `value`. `value` can be only one of the following: ||
| `intValue` | `string (https://developers.google.com/discovery/v1/type-format format)` 整數值。 |
| `doubleValue` | `number` 雙精度浮點數值。 |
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
| Union field `kind`. `kind` can be only one of the following: ||
| `artifactId` | `string` 來自 MLMD 的成品資源 ID。亦即成品資源名稱的最後一部分：`projects/{project}/locations/{location}/metadataStores/default/artifacts/{artifact_id}`。成品必須與管道位於相同的專案、位置與預設中繼資料存放區。 |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### PscInterfaceConfig

| JSON 表示法 |
|---|
| ``` { "networkAttachment": string, "dnsPeeringConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.DnsPeeringConfig`) } ] } ``` |

| 欄位 ||
|---|---|
| `networkAttachment` | `string` 選填。要附加至區域與使用者專案內資源的 Compute Engine [網路附加元件](https://cloud.google.com/vpc/docs/about-network-attachments)名稱。如要指定此欄位，必須已[建立網路附加元件](https://cloud.google.com/vpc/docs/create-manage-network-attachments#create-network-attachments)。此欄位僅適用於使用 PSC-I 的資源。 |
| `dnsPeeringConfigs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.DnsPeeringConfig`)`` 選填。DNS peering configurations.指定時，Agent Platform 會嘗試在租戶專案 VPC 中設定 DNS 對等互連區域，以便使用目標網路的 Cloud DNS 解析指定的網域。使用者必須在目標專案上將 dns.peer 角色授予 Agent Platform Service Agent。 |

### DnsPeeringConfig

| JSON 表示法 |
|---|
| ``` { "domain": string, "targetProject": string, "targetNetwork": string } ``` |

| 欄位 ||
|---|---|
| `domain` | `string` 必填。要建立對等互連的區域的 DNS 名稱後綴，例如 "my-internal-domain.corp."。結尾必須為點。 |
| `targetProject` | `string` 必填。裝載包含 'domain' 的 Cloud DNS 代管區域的專案 ID。Agent Platform Service Agent 需要此專案的 dns.peer 角色。 |
| `targetNetwork` | `string` 必填。'domain' 指定的 DNS 區域可見的 target_project 中的 VPC 網路名稱。 |

### PipelineTemplateMetadata

| JSON 表示法 |
|---|
| ``` { "version": string } ``` |

| 欄位 ||
|---|---|
| `version` | `string` 成品登錄中的 version_name。如果 `PipelineJob.template_uri` 來自支援的範本登錄，輸出中一律會顯示此欄位。格式為 "sha256:abcdef123456..."。 |

### CreateNotebookExecutionJobRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "notebookExecutionJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`) }, "notebookExecutionJobId": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。用於建立 NotebookExecutionJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `notebookExecutionJob` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`)`` 必填。要建立的 NotebookExecutionJob。 |
| `notebookExecutionJobId` | `string` 選填。使用者為 NotebookExecutionJob 指定的 ID。 |

### NotebookExecutionJob

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "executionTimeout": string, "scheduleResourceName": string, "jobState": enum (`JobState`), "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "kernelName": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, // Union field `notebook_source` can be only one of the following: "dataformRepositorySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`) }, "gcsNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`) }, "directNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`) } // End of list of possible types for union field `notebook_source`. // Union field `environment_spec` can be only one of the following: "notebookRuntimeTemplateResourceName": string, "customEnvironmentSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`) } // End of list of possible types for union field `environment_spec`. // Union field `execution_sink` can be only one of the following: "gcsOutputUri": string // End of list of possible types for union field `execution_sink`. // Union field `execution_identity` can be only one of the following: "executionUser": string, "serviceAccount": string // End of list of possible types for union field `execution_identity`. // Union field `runtime_environment` can be only one of the following: "workbenchRuntime": { object (`WorkbenchRuntime`) } // End of list of possible types for union field `runtime_environment`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。此 NotebookExecutionJob 的資源名稱。格式：`projects/{project_id}/locations/{location}/notebookExecutionJobs/{job_id}` |
| `displayName` | `string` NotebookExecutionJob 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `executionTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 執行工作以秒為單位的最長執行時間（預設為 86400 秒／24 小時）。以秒為單位的持續時間，最多 9 位小數，以 '`s`' 結尾。範例：`"3.5s"`。 |
| `scheduleResourceName` | `string` 若此工作由排程觸發，該排程的 Schedule 資源名稱。格式：`projects/{project_id}/locations/{location}/schedules/{schedule_id}` |
| `jobState` | ``enum (`JobState`)`` 僅供輸出。NotebookExecutionJob 的狀態。 |
| `status` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。在 NotebookExecutionJob 完成時填入。筆記本執行期間發生錯誤時，會填入錯誤詳細資料。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理 NotebookExecutionJobs。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前置字元，且不可變更。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `kernelName` | `string` 筆記本執行期間要使用的核心名稱。若未設定，則使用預設核心。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` 筆記本執行工作的客戶代管加密金鑰規格。如果 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookRuntimeTemplate` 具有加密規格，此欄位會自動填入。 |
| Union field `notebook_source`. The input notebook. `notebook_source` can be only one of the following: ||
| `dataformRepositorySource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`)`` 指向單一檔案筆記本存放區的 Dataform Repository。 |
| `gcsNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`)`` 指向 ipynb 檔案的 Cloud Storage 網址。格式：`gs://bucket/notebook_file.ipynb` |
| `directNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`)`` 輸入筆記本檔案的內容。 |
| Union field `environment_spec`. The compute config to use for an execution job. `environment_spec` can be only one of the following: ||
| `notebookRuntimeTemplateResourceName` | `string` 用來取得運算設定的 NotebookRuntimeTemplate。 |
| `customEnvironmentSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`)`` 執行工作的自訂運算設定。 |
| Union field `execution_sink`. The location to store the notebook execution result. `execution_sink` can be only one of the following: ||
| `gcsOutputUri` | `string` 要上傳結果的 Cloud Storage 位置。格式：`gs://bucket-name` |
| Union field `execution_identity`. The identity to run the execution as. `execution_identity` can be only one of the following: ||
| `executionUser` | `string` 執行作業時要使用的使用者電子郵件。僅 Colab 執行階段支援。 |
| `serviceAccount` | `string` 執行作業時要使用的服務帳戶。 |
| Union field `runtime_environment`. Runtime environment for the notebook execution job. If unspecified, the default runtime of Colab is used. `runtime_environment` can be only one of the following: ||
| `workbenchRuntime` | ``object (`WorkbenchRuntime`)`` 筆記本執行要使用的 Workbench 執行階段設定。 |

### DataformRepositorySource

| JSON 表示法 |
|---|
| ``` { "dataformRepositoryResourceName": string, "commitSha": string } ``` |

| 欄位 ||
|---|---|
| `dataformRepositoryResourceName` | `string` Dataform Repository 的資源名稱。格式：`projects/{project_id}/locations/{location}/repositories/{repository_id}` |
| `commitSha` | `string` 讀取存放區時要使用的提交 SHA。若未設定，則讀取 HEAD 的檔案。 |

### GcsNotebookSource

| JSON 表示法 |
|---|
| ``` { "uri": string, "generation": string } ``` |

| 欄位 ||
|---|---|
| `uri` | `string` 指向 ipynb 檔案的 Cloud Storage URI。格式：`gs://bucket/notebook_file.ipynb` |
| `generation` | `string` 要讀取的 Cloud Storage 物件版本。若未設定，則讀取物件的目前版本。請參閱 <https://cloud.google.com/storage/docs/metadata#generation-number>。 |

### DirectNotebookSource

| JSON 表示法 |
|---|
| ``` { "content": string } ``` |

| 欄位 ||
|---|---|
| `content` | `string (https://developers.google.com/discovery/v1/type-format format)` 輸入筆記本檔案的 base64 編碼內容。base64 編碼的字串。 |

### CustomEnvironmentSpec

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`) }, "persistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`) } } ``` |

| 欄位 ||
|---|---|
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`)`` 執行工作的單一機器規格。 |
| `persistentDiskSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`)`` 要附加至執行工作的持續性磁碟規格。 |
| `networkSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`)`` 執行工作要使用的網路設定。 |

### MachineSpec

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`) } } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 不可變更。機器類型。請參閱 [支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types)、[支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `DeployedModel`，此欄位為選填，預設值為 `n1-standard-2`。對於 `BatchPredictionJob` 或做為 `WorkerPoolSpec` 的一部分，此欄位為必填。 |
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可依 `accelerator_count` 附加至機器的加速器類型。 |
| `acceleratorCount` | `integer` 要附加至機器的加速器數量。對於加速器最佳化機器類型（<https://cloud.google.com/compute/docs/accelerator-optimized-machines>，可將 accelerator_count 設為 1 至 N，適用於具有 N 個 GPU 的機器。如果 accelerator_count 小於或等於 N / 2，Vertex 會將模型的複本共同排程至同一部 VM，以節省成本。舉例來說，如果機器類型為 a3-highgpu-8g，具有 8 個 H100 GPU，可將 accelerator_count 設為 1 至 8。如果 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型複本共同排程至同一部 VM，以節省成本。共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給該 VM 上的複本。舉例來說，可以預期在 8 GPU VM 中要求 2 個 GPU 的共同排程複本，將獲得該 VM 的 25% CPU、記憶體與儲存空間。請注意，此功能與 \[multihost_gpu_node_count\]\[\] 不相容。設定 multihost_gpu_node_count 時，將不會啟用共同排程。 |
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定時，要求的加速器會分割成較小的 GPU 分割區。舉例來說，如果要求 8 個 NVIDIA A100 GPU 單元，且 gpu_partition_size="1g.10gb"，服務會建立 8 \* 7 = 56 個已分割的 MIG 執行個體。分割區大小必須是要求的加速器支援的值。如需可用的分割區大小，請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions)。如果已設定，accelerator_count 應設為 1。 |
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 提供的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。 |
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何使用預留資源的設定。 |

### ReservationAffinity

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| 欄位 ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預留親和性類型。 |
| `key` | `string` 選填。對應於預留資源的標籤鍵。若要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 做為鍵，並指定您的預留名稱做為其值。 |
| `values[]` | `string` 選填。對應於預留資源的標籤值。必須是預留或預留區塊的完整資源名稱。 |

### PersistentDiskSpec

| JSON 表示法 |
|---|
| ``` { "diskType": string, "diskSizeGb": string } ``` |

| 欄位 ||
|---|---|
| `diskType` | `string` 磁碟類型（預設為 "pd-standard"）。有效值："pd-ssd"（Persistent Disk 固態硬碟）、"pd-standard"（Persistent Disk 傳統硬碟）、"pd-balanced"（平衡式 Persistent Disk）、"pd-extreme"（極致 Persistent Disk） |
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 磁碟大小（以 GB 計，預設為 100GB）。 |

### NetworkSpec

| JSON 表示法 |
|---|
| ``` { "enableInternetAccess": boolean, "network": string, "subnetwork": string } ``` |

| 欄位 ||
|---|---|
| `enableInternetAccess` | `boolean` 是否啟用公開網際網路存取。預設為 false。 |
| `network` | `string` Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) 的完整名稱 |
| `subnetwork` | `string` 此執行個體所在子網路的名稱。格式：`projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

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
| `scheduledRunTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 根據使用者指定排程的排程執行時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `runResponse` | `string` 排程執行的回應。 |

### FieldMask

| JSON 表示法 |
|---|
| ``` { "paths": [ string ] } ``` |

| 欄位 ||
|---|---|
| `paths[]` | `string` 欄位遮罩路徑的集合。 |

## 輸出結構描述

Schedule 的執行個體會根據使用者指定的時間規格與 API 請求類型，定期排程執行作業以進行 API 呼叫。

### Schedule

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "startTime": string, "endTime": string, "maxRunCount": string, "startedRunCount": string, "state": enum (`State`), "createTime": string, "updateTime": string, "nextRunTime": string, "lastPauseTime": string, "lastResumeTime": string, "maxConcurrentRunCount": string, "maxConcurrentActiveRunCount": string, "allowQueueing": boolean, "catchUp": boolean, "lastScheduledRunResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RunResponse`) }, // Union field `time_specification` can be only one of the following: "cron": string // End of list of possible types for union field `time_specification`. // Union field `request` can be only one of the following: "createPipelineJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CreatePipelineJobRequest`) }, "createNotebookExecutionJobRequest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CreateNotebookExecutionJobRequest`) } // End of list of possible types for union field `request`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 不可變更。Schedule 的資源名稱。 |
| `displayName` | `string` 必填。使用者提供的 Schedule 名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。可排程首次執行的起始時間戳記。若未指定，預設為 Schedule 的建立時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。此後不再排程新執行的時間戳記。若有指定，當到達 end_time 或 scheduled_run_count \>= max_run_count 時，排程即完成。若未指定，新的執行會持續排程，直到此 Schedule 暫停或刪除為止。已排程的執行仍可執行至完成。若未指定，則不設定。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `maxRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。排程的執行次數上限。若有指定，當 started_run_count \>= max_run_count 或到達 end_time 時，排程即完成。若未指定，新的執行會持續排程，直到此 Schedule 暫停或刪除為止。已排程的執行仍可執行至完成。若未指定，則不設定。 |
| `startedRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此排程已啟動的執行次數。 |
| `state` | ``enum (`State`)`` 僅供輸出。此 Schedule 的狀態。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 的更新時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `nextRunTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 應排程下一次執行的時間戳記。next_run_time 位於過去，表示執行落後於排程啟動。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `lastPauseTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 上次暫停的時間戳記。若從未暫停，則不設定。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `lastResumeTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Schedule 上次恢復的時間戳記。若從未從暫停狀態恢復，則不設定。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `maxConcurrentRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。此 Schedule 可同時啟動的執行次數上限。此上限適用於啟動排程請求，而非請求所建立的作業／工作執行（如適用）。 |
| `maxConcurrentActiveRunCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。指定此 Schedule 可同時執行的作用中執行次數上限。此欄位限制可同時處於非最終狀態的執行次數。目前此欄位僅支援 CreatePipelineJobRequest 類型的請求。 |
| `allowQueueing` | `boolean` 選填。達到 max_concurrent_runs 上限時，新的排程執行是否可排入佇列。若設為 true，新的執行會排入佇列，而非略過。預設為 false。 |
| `catchUp` | `boolean` 僅供輸出。從 PAUSED 狀態恢復排程時，是否補排錯過的執行。若設為 true，系統會排程所有錯過的執行。補排完成後，才會排程新的執行。預設為 false。 |
| `lastScheduledRunResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RunResponse`)`` 僅供輸出。上次排程執行的回應。此回應適用於啟動排程請求，而非請求所建立的作業／工作執行（如適用）。若尚未排程任何執行，則不設定。 |
| Union field `time_specification`. Required. The time specification to launch scheduled runs. `time_specification` can be only one of the following: ||
| `cron` | `string` 用於啟動排程執行的 Cron 排程（<https://en.wikipedia.org/wiki/Cron>）。如要明確設定 cron 排程的時區，請在 cron 排程中加入前置字元："CRON_TZ=${IANA_TIME_ZONE}" 或 "TZ=${IANA_TIME_ZONE}"。${IANA_TIME_ZONE} 只能是 IANA 時區資料庫中的有效字串。舉例來說："CRON_TZ=America/New_York 1 \* \* \* \*" 或 "TZ=America/New_York 1 \* \* \* \*"。 |
| Union field `request`. Required. The API request template to launch the scheduled runs. User-specified ID is not supported in the request template. `request` can be only one of the following: ||
| `createPipelineJobRequest` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CreatePipelineJobRequest`)`` `PipelineService.CreatePipelineJob` 的請求。CreatePipelineJobRequest.parent 欄位為必填（格式：projects/{project}/locations/{location}）。 |
| `createNotebookExecutionJobRequest` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CreateNotebookExecutionJobRequest`)`` `NotebookService.CreateNotebookExecutionJob` 的請求。 |

### CreatePipelineJobRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "pipelineJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJob`) }, "pipelineJobId": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要建立 PipelineJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `pipelineJob` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJob`)`` 必填。要建立的 PipelineJob。 |
| `pipelineJobId` | `string` 要供 PipelineJob 使用的 ID，將成為 PipelineJob 名稱的最後一個組成部分。若未提供，系統會自動產生 ID。此值應少於 128 個字元，有效字元為 `/[a-z][0-9]-/`。 |

### PipelineJob

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "pipelineSpec": { object }, "state": enum (`PipelineState`), "jobDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJobDetail`) }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "labels": { string: string, ... }, "runtimeConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RuntimeConfig`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "serviceAccount": string, "network": string, "reservedIpRanges": [ string ], "pscInterfaceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PscInterfaceConfig`) }, "templateUri": string, "templateMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTemplateMetadata`) }, "scheduleName": string, "preflightValidations": boolean } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。PipelineJob 的資源名稱。 |
| `displayName` | `string` Pipeline 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管道建立時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管道開始時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管道結束時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 PipelineJob 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `pipelineSpec` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 管道的編譯定義，以 `JSON` 物件表示。定義管道的結構，包含其元件、工作與參數。此規格是透過使用 `Python` 編譯以 `Kubeflow Pipelines SDK` 定義的管道函式所產生。 |
| `state` | ``enum (`PipelineState`)`` 僅供輸出。工作的詳細狀態。 |
| `jobDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineJobDetail`)`` 僅供輸出。管道執行的詳細資料。清單檢視中不提供。 |
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。管道執行期間發生的錯誤。僅在管道狀態為 FAILED 或 CANCELLED 時填入。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理 PipelineJob。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。請注意，Agent Platform Pipelines 有一些保留的標籤鍵。- `vertex-ai-pipelines-run-billing-id`：使用者設定的值將會遭到覆寫。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `runtimeConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.RuntimeConfig`)`` 管道的執行階段設定。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` pipelineJob 的客戶代管加密金鑰規格。若有設定，此 PipelineJob 及其所有子資源都會受到此金鑰保護。 |
| `serviceAccount` | `string` 管道工作負載執行時所用的服務帳戶。若未指定，將使用專案中的 Compute Engine 預設服務帳戶。請參閱 <https://cloud.google.com/compute/docs/access/service-accounts#default_service_account>。啟動管道的使用者必須具備此服務帳戶的 `iam.serviceAccounts.actAs` 權限。 |
| `network` | `string` 要與 Pipeline Job 工作負載建立對等的 Compute Engine [網路](https://docs.cloud.google.com/compute/docs/networks-and-firewalls#networks) 全名。例如 `projects/12345/global/networks/myVPC`。[Format](https://docs.cloud.google.com/compute/docs/reference/rest/v1/networks/insert) 的格式為 `projects/{project}/global/networks/{network}`。其中 {project} 是專案編號，例如 `12345`；{network} 則是網路名稱。網路必須已設定私人服務存取。Pipeline job 會將網路設定套用至正在啟動的 Google Cloud 資源（若有套用），例如 Agent Platform Training 或 Dataflow 工作。若未指定，工作負載不會與任何網路建立對等。 |
| `reservedIpRanges[]` | `string` 可用於此 Pipeline Job 工作負載的 VPC 網路下預留 IP 範圍名稱清單。若有設定，我們會在提供的 IP 範圍內部署 Pipeline Job 的工作負載。否則，工作會部署至所提供 VPC 網路下的任何 IP 範圍。Example: \['vertex-ai-ip-range'\]. |
| `pscInterfaceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PscInterfaceConfig`)`` 選填。PipelineJob 的 PSC-I 設定。 |
| `templateUri` | `string` 若 `PipelineJob.pipeline_spec` 為空，會從此處下載範本的範本 URI。目前僅支援來自 Vertex Template Registry \& Gallery 的 URI。請參閱 <https://cloud.google.com/vertex-ai/docs/pipelines/create-pipeline-template>。 |
| `templateMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTemplateMetadata`)`` 僅供輸出。Pipeline template metadata.如果 `PipelineJob.template_uri` 來自支援的範本登錄，系統會填入相關欄位。 |
| `scheduleName` | `string` 僅供輸出。排程資源名稱。僅在 Pipeline 由 Schedule API 建立時傳回。 |
| `preflightValidations` | `boolean` 選填。是否在建立工作前執行元件層級驗證。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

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
| Union field `kind`. The kind of value. `kind` can be only one of the following: ||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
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
| `pipelineContext` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`)`` 僅供輸出。管道的上下文。 |
| `pipelineRunContext` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Context`)`` 僅供輸出。目前管道執行的上下文。 |
| `taskDetails[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskDetail`)`` 僅供輸出。管道下工作的執行階段詳細資料。 |

### Context

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "parentContexts": [ string ], "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 不可變更。Context 的資源名稱。 |
| `displayName` | `string` 使用者提供的 Context 顯示名稱。長度最多可為 128 個 Unicode 字元。 |
| `etag` | `string` 用於執行一致讀取-修改-寫入更新的 eTag。若未設定，會進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的 Contexts。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 Context 最多可關聯 64 個使用者標籤（系統標籤除外）。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Context 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Context 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `parentContexts[]` | `string` 僅供輸出。此 Context 的父系 Context 資源名稱清單。一個 Context 最多可有 10 個 parent_contexts。 |
| `schemaTitle` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `schemaVersion` | `string` 要使用的 schema_name 中結構描述版本。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Context 的屬性。頂層中繼資料索引鍵的前後空格將會被修剪。此欄位的容量不得超過 200KB。 |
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
| `taskId` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。系統產生的工作 ID。 |
| `parentTaskId` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。若工作位於元件範圍內，父工作的 ID。若工作位於根層級，則為空。 |
| `taskName` | `string` 僅供輸出。在 `pipeline_spec` 中定義的工作的使用者指定名稱。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作建立時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作開始時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作結束時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `executorDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskExecutorDetail`)`` 僅供輸出。The detailed execution info. |
| `state` | ``enum (`State`)`` 僅供輸出。工作狀態。 |
| `execution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Execution`)`` 僅供輸出。工作的執行中繼資料。 |
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。工作執行期間發生的錯誤。僅在工作狀態為 FAILED 或 CANCELLED 時填入。 |
| `pipelineTaskStatus[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.PipelineTaskStatus`)`` 僅供輸出。工作狀態清單。此欄位會記錄工作狀態隨時間的變化。 |
| `inputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`))`` 僅供輸出。工作的執行階段輸入成品。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `outputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ArtifactList`))`` 僅供輸出。工作的執行階段輸出成品。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `taskUniqueName` | `string` 僅供輸出。工作的唯一名稱。此欄位用於重新執行管道工作。Console UI 與 Agent Platform SDK 將支援觸發管道工作重新執行。此名稱是將所有父工作名稱與工作名稱串連而成。舉例來說，如果名為 "child_task" 的工作有父工作 "parent_task_1"，而 parent task 1 的父工作為 "parent_task_2"，則工作唯一名稱為 "parent_task_2.parent_task_1.child_task"。 |

### PipelineTaskExecutorDetail

| JSON 表示法 |
|---|
| ``` { // Union field `details` can be only one of the following: "containerDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ContainerDetail`) }, "customJobDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CustomJobDetail`) } // End of list of possible types for union field `details`. } ``` |

| 欄位 ||
|---|---|
| Union field `details`. `details` can be only one of the following: ||
| `containerDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.ContainerDetail`)`` 僅供輸出。容器執行器的詳細資訊。 |
| `customJobDetail` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.CustomJobDetail`)`` 僅供輸出。自訂工作執行器的詳細資訊。 |

### ContainerDetail

| JSON 表示法 |
|---|
| ``` { "mainJob": string, "preCachingCheckJob": string, "failedMainJobs": [ string ], "failedPreCachingCheckJobs": [ string ] } ``` |

| 欄位 ||
|---|---|
| `mainJob` | `string` 僅供輸出。主要容器執行的 `CustomJob` 名稱。 |
| `preCachingCheckJob` | `string` 僅供輸出。預先快取檢查容器執行的 `CustomJob` 名稱。如果 `PipelineJob.pipeline_spec` 在生命週期事件中指定了 `pre_caching_check` 掛鉤，此工作即可使用。 |
| `failedMainJobs[]` | `string` 僅供輸出。先前失敗的主要容器執行 `CustomJob` 的名稱。清單包含所有嘗試，依時間先後順序排列。 |
| `failedPreCachingCheckJobs[]` | `string` 僅供輸出。先前失敗的預先快取檢查容器執行 `CustomJob` 的名稱。如果 `PipelineJob.pipeline_spec` 在生命週期事件中指定了 `pre_caching_check` 掛鉤，此工作即可使用。清單包含所有嘗試，依時間先後順序排列。 |

### CustomJobDetail

| JSON 表示法 |
|---|
| ``` { "job": string, "failedJobs": [ string ] } ``` |

| 欄位 ||
|---|---|
| `job` | `string` 僅供輸出。`CustomJob` 的名稱。 |
| `failedJobs[]` | `string` 僅供輸出。先前失敗的 `CustomJob` 名稱。清單包含所有嘗試，依時間先後順序排列。 |

### Execution

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "state": enum (`State`), "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。Execution 的資源名稱。 |
| `displayName` | `string` 使用者提供的 Execution 顯示名稱。長度最多可為 128 個 Unicode 字元。 |
| `state` | ``enum (`State`)`` 此 Execution 的狀態。這是 Execution 的屬性，不代表或記錄任何進行中的程序。此屬性由用戶端（例如 Agent Platform Pipelines）管理，系統不會規定或檢查狀態轉換的有效性。 |
| `etag` | `string` 用於執行一致讀取-修改-寫入更新的 eTag。若未設定，會進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的 Executions。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 Execution 最多可關聯 64 個使用者標籤（系統標籤除外）。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Execution 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Execution 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `schemaTitle` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `schemaVersion` | `string` 要使用的 `schema_title` 中結構描述版本。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Execution 的屬性。頂層中繼資料索引鍵的前後空格將會被修剪。此欄位的容量不得超過 200KB。 |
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
| `code` | `integer` 狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string` 面向開發人員的錯誤訊息，應以英文撰寫。任何面向使用者的錯誤訊息都應本地化，並在 `google.rpc.Status.details` 欄位中傳送，或由用戶端本地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 可識別已序列化 Protobuf 訊息的類型，使用由以斜線結尾的前置字元與完整類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型的標準形式完整名稱，不含前導點。請勿在這些 URI 參照上撰寫配置，以免用戶端嘗試連繫這些參照。前置字元是任意的，Protobuf 實作應直接去除最後一個 `/` 之前的所有內容（包含該斜線）以識別類型。`type.googleapis.com/` 是某些舊版實作要求的常見預設前置字元。此前置字元並不表示類型的來源，且含有此前置字元的 URI 不應回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言），參照內容只能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原逸出，以免與現有剖析器混淆。舉例來說，`type.googleapis.com%2FFoo` 應予以拒絕。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作此服務，且認為連繫這些網址有問題並可能造成安全性問題。請勿嘗試連繫類型網址。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述之類型的 Protobuf 序列化內容。Base64 編碼的字串。 |

### PipelineTaskStatus

| JSON 表示法 |
|---|
| ``` { "updateTime": string, "state": enum (`State`), "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) } } ``` |

| 欄位 ||
|---|---|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此狀態的更新時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `state` | ``enum (`State`)`` 僅供輸出。工作的狀態。 |
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。此狀態期間發生的錯誤。當狀態為任何非最終狀態 (PENDING/RUNNING/CANCELLING) 或 FAILED 狀態時，可能會設定此欄位。如果狀態為 FAILED，此處的錯誤是最終錯誤，不會重試。如果狀態為非最終狀態，該錯誤表示正在重試的系統錯誤。 |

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
| `artifacts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Artifact`)`` 僅供輸出。成品中繼資料清單。 |

### Artifact

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "uri": string, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "state": enum (`State`), "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。Artifact 的資源名稱。 |
| `displayName` | `string` 使用者提供的 Artifact 顯示名稱。長度最多可為 128 個 Unicode 字元。 |
| `uri` | `string` 成品檔案的統一資源識別碼。若無實際成品檔案，此欄位可能為空。 |
| `etag` | `string` 用於執行一致讀取-修改-寫入更新的 eTag。若未設定，會進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的 Artifacts。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 Artifact 最多可關聯 64 個使用者標籤（系統標籤除外）。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Artifact 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Artifact 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `state` | ``enum (`State`)`` 此 Artifact 的狀態。這是 Artifact 的屬性，不代表或記錄任何進行中的程序。此屬性由用戶端（例如 Agent Platform Pipelines）管理，系統不會規定或檢查狀態轉換的有效性。 |
| `schemaTitle` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `schemaVersion` | `string` 要使用的 schema_name 中結構描述版本。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `metadata` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Artifact 的屬性。頂層中繼資料索引鍵的前後空格將會被修剪。此欄位的容量不得超過 200KB。 |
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
| `parameters (deprecated)` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.Value_1`))`` > [!WARNING] > 此項目已淘汰！已淘汰。請改用 `RuntimeConfig.parameter_values`。PipelineJob 的執行階段參數。這些參數會在執行階段傳入 `PipelineJob.pipeline_spec`，以取代其中的預留位置。此欄位適用於使用 `PipelineJob.pipeline_spec.schema_version` 2.0.0 以下版本建置的管道，例如使用 Kubeflow Pipelines SDK 1.8 以下版本建置的管道。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `gcsOutputDirectory` | `string` 必填。Cloud Storage 值區中的路徑，系統會將其視為管道的根輸出目錄。系統會使用此路徑產生輸出成品的路徑。成品路徑會在指定的輸出目錄下，以子路徑模式 `{job_id}/{task_id}/{output_key}` 產生。此管道中指定的服務帳戶必須具備此值區的 `storage.objects.get` 與 `storage.objects.create` 權限。 |
| `parameterValues` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` PipelineJob 的執行階段參數。這些參數會在執行階段傳入 `PipelineJob.pipeline_spec`，以取代其中的預留位置。此欄位適用於使用 `PipelineJob.pipeline_spec.schema_version` 2.1.0 建置的管道，例如使用 Kubeflow Pipelines SDK 1.9 以上版本與 v2 DSL 建置的管道。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `failurePolicy` | ``enum (`PipelineFailurePolicy`)`` 代表管道的失敗政策。目前管道的預設行為是持續執行，直到沒有更多工作可以執行為止，也就是 PIPELINE_FAILURE_POLICY_FAIL_SLOW。不過，如果管道設為 PIPELINE_FAILURE_POLICY_FAIL_FAST，當有工作失敗時，管道會停止排程任何新工作。已排程的工作會繼續執行至完成。 |
| `inputArtifacts` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.InputArtifact`))`` PipelineJob 的執行階段成品。索引鍵為輸入成品名稱，值則是其中一個 InputArtifact。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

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
| Union field `value`. `value` can be only one of the following: ||
| `intValue` | `string (https://developers.google.com/discovery/v1/type-format format)` 整數值。 |
| `doubleValue` | `number` 雙精度浮點數值。 |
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
| Union field `kind`. `kind` can be only one of the following: ||
| `artifactId` | `string` 來自 MLMD 的成品資源 ID。亦即成品資源名稱的最後一部分：`projects/{project}/locations/{location}/metadataStores/default/artifacts/{artifact_id}`。成品必須與管道位於相同的專案、位置與預設中繼資料存放區。 |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### PscInterfaceConfig

| JSON 表示法 |
|---|
| ``` { "networkAttachment": string, "dnsPeeringConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.DnsPeeringConfig`) } ] } ``` |

| 欄位 ||
|---|---|
| `networkAttachment` | `string` 選填。要附加至區域與使用者專案內資源的 Compute Engine [網路附加元件](https://cloud.google.com/vpc/docs/about-network-attachments)名稱。如要指定此欄位，必須已[建立網路附加元件](https://cloud.google.com/vpc/docs/create-manage-network-attachments#create-network-attachments)。此欄位僅適用於使用 PSC-I 的資源。 |
| `dnsPeeringConfigs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule#Input.Schema.DnsPeeringConfig`)`` 選填。DNS peering configurations.指定時，Agent Platform 會嘗試在租戶專案 VPC 中設定 DNS 對等互連區域，以便使用目標網路的 Cloud DNS 解析指定的網域。使用者必須在目標專案上將 dns.peer 角色授予 Agent Platform Service Agent。 |

### DnsPeeringConfig

| JSON 表示法 |
|---|
| ``` { "domain": string, "targetProject": string, "targetNetwork": string } ``` |

| 欄位 ||
|---|---|
| `domain` | `string` 必填。要建立對等互連的區域的 DNS 名稱後綴，例如 "my-internal-domain.corp."。結尾必須為點。 |
| `targetProject` | `string` 必填。裝載包含 'domain' 的 Cloud DNS 代管區域的專案 ID。Agent Platform Service Agent 需要此專案的 dns.peer 角色。 |
| `targetNetwork` | `string` 必填。'domain' 指定的 DNS 區域可見的 target_project 中的 VPC 網路名稱。 |

### PipelineTemplateMetadata

| JSON 表示法 |
|---|
| ``` { "version": string } ``` |

| 欄位 ||
|---|---|
| `version` | `string` 成品登錄中的 version_name。如果 `PipelineJob.template_uri` 來自支援的範本登錄，輸出中一律會顯示此欄位。格式為 "sha256:abcdef123456..."。 |

### CreateNotebookExecutionJobRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "notebookExecutionJob": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`) }, "notebookExecutionJobId": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。用於建立 NotebookExecutionJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `notebookExecutionJob` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.NotebookExecutionJob`)`` 必填。要建立的 NotebookExecutionJob。 |
| `notebookExecutionJobId` | `string` 選填。使用者為 NotebookExecutionJob 指定的 ID。 |

### NotebookExecutionJob

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "executionTimeout": string, "scheduleResourceName": string, "jobState": enum (`JobState`), "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "kernelName": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, // Union field `notebook_source` can be only one of the following: "dataformRepositorySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`) }, "gcsNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`) }, "directNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`) } // End of list of possible types for union field `notebook_source`. // Union field `environment_spec` can be only one of the following: "notebookRuntimeTemplateResourceName": string, "customEnvironmentSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`) } // End of list of possible types for union field `environment_spec`. // Union field `execution_sink` can be only one of the following: "gcsOutputUri": string // End of list of possible types for union field `execution_sink`. // Union field `execution_identity` can be only one of the following: "executionUser": string, "serviceAccount": string // End of list of possible types for union field `execution_identity`. // Union field `runtime_environment` can be only one of the following: "workbenchRuntime": { object (`WorkbenchRuntime`) } // End of list of possible types for union field `runtime_environment`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。此 NotebookExecutionJob 的資源名稱。格式：`projects/{project_id}/locations/{location}/notebookExecutionJobs/{job_id}` |
| `displayName` | `string` NotebookExecutionJob 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `executionTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 執行工作以秒為單位的最長執行時間（預設為 86400 秒／24 小時）。以秒為單位的持續時間，最多 9 位小數，以 '`s`' 結尾。範例：`"3.5s"`。 |
| `scheduleResourceName` | `string` 若此工作由排程觸發，該排程的 Schedule 資源名稱。格式：`projects/{project_id}/locations/{location}/schedules/{schedule_id}` |
| `jobState` | ``enum (`JobState`)`` 僅供輸出。NotebookExecutionJob 的狀態。 |
| `status` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。在 NotebookExecutionJob 完成時填入。筆記本執行期間發生錯誤時，會填入錯誤詳細資料。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理 NotebookExecutionJobs。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前置字元，且不可變更。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `kernelName` | `string` 筆記本執行期間要使用的核心名稱。若未設定，則使用預設核心。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` 筆記本執行工作的客戶代管加密金鑰規格。如果 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NotebookRuntimeTemplate` 具有加密規格，此欄位會自動填入。 |
| Union field `notebook_source`. The input notebook. `notebook_source` can be only one of the following: ||
| `dataformRepositorySource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DataformRepositorySource`)`` 指向單一檔案筆記本存放區的 Dataform Repository。 |
| `gcsNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.GcsNotebookSource`)`` 指向 ipynb 檔案的 Cloud Storage 網址。格式：`gs://bucket/notebook_file.ipynb` |
| `directNotebookSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.DirectNotebookSource`)`` 輸入筆記本檔案的內容。 |
| Union field `environment_spec`. The compute config to use for an execution job. `environment_spec` can be only one of the following: ||
| `notebookRuntimeTemplateResourceName` | `string` 用來取得運算設定的 NotebookRuntimeTemplate。 |
| `customEnvironmentSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job#Input.Schema.CustomEnvironmentSpec`)`` 執行工作的自訂運算設定。 |
| Union field `execution_sink`. The location to store the notebook execution result. `execution_sink` can be only one of the following: ||
| `gcsOutputUri` | `string` 要上傳結果的 Cloud Storage 位置。格式：`gs://bucket-name` |
| Union field `execution_identity`. The identity to run the execution as. `execution_identity` can be only one of the following: ||
| `executionUser` | `string` 執行作業時要使用的使用者電子郵件。僅 Colab 執行階段支援。 |
| `serviceAccount` | `string` 執行作業時要使用的服務帳戶。 |
| Union field `runtime_environment`. Runtime environment for the notebook execution job. If unspecified, the default runtime of Colab is used. `runtime_environment` can be only one of the following: ||
| `workbenchRuntime` | ``object (`WorkbenchRuntime`)`` 筆記本執行要使用的 Workbench 執行階段設定。 |

### DataformRepositorySource

| JSON 表示法 |
|---|
| ``` { "dataformRepositoryResourceName": string, "commitSha": string } ``` |

| 欄位 ||
|---|---|
| `dataformRepositoryResourceName` | `string` Dataform Repository 的資源名稱。格式：`projects/{project_id}/locations/{location}/repositories/{repository_id}` |
| `commitSha` | `string` 讀取存放區時要使用的提交 SHA。若未設定，則讀取 HEAD 的檔案。 |

### GcsNotebookSource

| JSON 表示法 |
|---|
| ``` { "uri": string, "generation": string } ``` |

| 欄位 ||
|---|---|
| `uri` | `string` 指向 ipynb 檔案的 Cloud Storage URI。格式：`gs://bucket/notebook_file.ipynb` |
| `generation` | `string` 要讀取的 Cloud Storage 物件版本。若未設定，則讀取物件的目前版本。請參閱 <https://cloud.google.com/storage/docs/metadata#generation-number>。 |

### DirectNotebookSource

| JSON 表示法 |
|---|
| ``` { "content": string } ``` |

| 欄位 ||
|---|---|
| `content` | `string (https://developers.google.com/discovery/v1/type-format format)` 輸入筆記本檔案的 base64 編碼內容。base64 編碼的字串。 |

### CustomEnvironmentSpec

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`) }, "persistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`) } } ``` |

| 欄位 ||
|---|---|
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.MachineSpec`)`` 執行工作的單一機器規格。 |
| `persistentDiskSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.PersistentDiskSpec`)`` 要附加至執行工作的持續性磁碟規格。 |
| `networkSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.NetworkSpec`)`` 執行工作要使用的網路設定。 |

### MachineSpec

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`) } } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 不可變更。機器類型。請參閱 [支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types)、[支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `DeployedModel`，此欄位為選填，預設值為 `n1-standard-2`。對於 `BatchPredictionJob` 或做為 `WorkerPoolSpec` 的一部分，此欄位為必填。 |
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可依 `accelerator_count` 附加至機器的加速器類型。 |
| `acceleratorCount` | `integer` 要附加至機器的加速器數量。對於加速器最佳化機器類型（<https://cloud.google.com/compute/docs/accelerator-optimized-machines>，可將 accelerator_count 設為 1 至 N，適用於具有 N 個 GPU 的機器。如果 accelerator_count 小於或等於 N / 2，Vertex 會將模型的複本共同排程至同一部 VM，以節省成本。舉例來說，如果機器類型為 a3-highgpu-8g，具有 8 個 H100 GPU，可將 accelerator_count 設為 1 至 8。如果 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型複本共同排程至同一部 VM，以節省成本。共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給該 VM 上的複本。舉例來說，可以預期在 8 GPU VM 中要求 2 個 GPU 的共同排程複本，將獲得該 VM 的 25% CPU、記憶體與儲存空間。請注意，此功能與 \[multihost_gpu_node_count\]\[\] 不相容。設定 multihost_gpu_node_count 時，將不會啟用共同排程。 |
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定時，要求的加速器會分割成較小的 GPU 分割區。舉例來說，如果要求 8 個 NVIDIA A100 GPU 單元，且 gpu_partition_size="1g.10gb"，服務會建立 8 \* 7 = 56 個已分割的 MIG 執行個體。分割區大小必須是要求的加速器支援的值。如需可用的分割區大小，請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions)。如果已設定，accelerator_count 應設為 1。 |
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 提供的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。 |
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何使用預留資源的設定。 |

### ReservationAffinity

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| 欄位 ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預留親和性類型。 |
| `key` | `string` 選填。對應於預留資源的標籤鍵。若要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 做為鍵，並指定您的預留名稱做為其值。 |
| `values[]` | `string` 選填。對應於預留資源的標籤值。必須是預留或預留區塊的完整資源名稱。 |

### PersistentDiskSpec

| JSON 表示法 |
|---|
| ``` { "diskType": string, "diskSizeGb": string } ``` |

| 欄位 ||
|---|---|
| `diskType` | `string` 磁碟類型（預設為 "pd-standard"）。有效值："pd-ssd"（Persistent Disk 固態硬碟）、"pd-standard"（Persistent Disk 傳統硬碟）、"pd-balanced"（平衡式 Persistent Disk）、"pd-extreme"（極致 Persistent Disk） |
| `diskSizeGb` | `string (https://developers.google.com/discovery/v1/type-format format)` 磁碟大小（以 GB 計，預設為 100GB）。 |

### NetworkSpec

| JSON 表示法 |
|---|
| ``` { "enableInternetAccess": boolean, "network": string, "subnetwork": string } ``` |

| 欄位 ||
|---|---|
| `enableInternetAccess` | `boolean` 是否啟用公開網際網路存取。預設為 false。 |
| `network` | `string` Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) 的完整名稱 |
| `subnetwork` | `string` 此執行個體所在子網路的名稱。格式：`projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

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
| `scheduledRunTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 根據使用者指定排程的排程執行時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `runResponse` | `string` 排程執行的回應。 |

### 工具註解

破壞性提示： ✅ \| 冪等性提示： ✅ \| 唯讀提示： ❌ \| 開放世界提示： ❌