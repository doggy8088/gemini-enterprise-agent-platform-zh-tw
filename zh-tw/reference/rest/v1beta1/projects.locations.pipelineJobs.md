---
title: "資源：PipelineJob"
original_title: "Resource: PipelineJob"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：PipelineJob

機器學習 PipelineJob 的執行個體。
欄位 `name` `string` 僅供輸出。PipelineJob 的資源名稱。
`displayName` `string` 管線的顯示名稱。名稱長度最多可達 128 個字元，可由任何 UTF-8 字元組成。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管線建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管線開始的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。管線結束的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 PipelineJob 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`pipelineSpec` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 已編譯的管線定義，以 `JSON` 物件表示。定義管線的結構，包括其元件、工作和參數。此規格是透過使用 `Kubeflow Pipelines SDK` 編譯以 `Python` 定義的管線函式所產生。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PipelineState`)`` 僅供輸出。作業的詳細狀態。
`jobDetail` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineJobDetail`)`` 僅供輸出。管線執行的詳細資訊。無法在清單檢視中使用。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。管線執行期間發生的錯誤。只有在管線狀態為 FAILED 或 CANCELLED 時才會填入。
`labels` `map (key: string, value: string)` 用於整理 PipelineJob 的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

詳情與標籤範例請參閱 <https://goo.gl/xmQnxf>。

請注意，Agent Platform Pipelines 有一些保留的標籤鍵。- `vertex-ai-pipelines-run-billing-id`，使用者設定的值會遭到覆寫。
`runtimeConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.RuntimeConfig`)`` 管線的執行階段設定。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 管線作業的客戶自控加密金鑰規格。若已設定，此 PipelineJob 及其所有子資源都會由此金鑰保護。
`serviceAccount` `string` 管線工作負載執行時所使用的服務帳戶。若未指定，將使用專案中的 Compute Engine 預設服務帳戶。請參閱 <https://cloud.google.com/compute/docs/access/service-accounts#default_service_account>

啟動管線的使用者必須具備此服務帳戶的 `iam.serviceAccounts.actAs` 權限。
`network` `string` Compute Engine [網路](https://docs.cloud.google.com/compute/docs/networks-and-firewalls#networks)的完整名稱，PipelineJob 的工作負載應與該網路對接。例如：`projects/12345/global/networks/myVPC`。[格式](https://docs.cloud.google.com/compute/docs/reference/rest/v1/networks/insert)為 `projects/{project}/global/networks/{network}` 形式。其中 {project} 是專案編號，例如 `12345`，{network} 是網路名稱。

必須已為該網路設定私人服務存取權。若已套用，管線作業會將網路設定套用至正在啟動的 Google Cloud 資源，例如 Agent Platform Training 或 Dataflow 作業。若未指定，工作負載不會與任何網路對接。
`reservedIpRanges[]` `string` 可在 VPC 網路下用於此 PipelineJob 工作負載的保留 IP 範圍名稱清單。

若已設定，我們會在提供的 IP 範圍內部署 PipelineJob 的工作負載。否則，作業會部署到所提供 VPC 網路下的任何 IP 範圍。

範例：\['vertex-ai-ip-range'\]。
`pscInterfaceConfig` ``object (`PscInterfaceConfig`)`` 選填。PipelineJob 的 PSC-I 設定。
`templateUri` `string` 範本 URI；若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.pipeline_spec` 為空值，範本將從該 URI 下載。目前僅支援來自 Vertex Template Registry \& Gallery 的 URI。請參考 <https://cloud.google.com/vertex-ai/docs/pipelines/create-pipeline-template>。
`templateMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineTemplateMetadata`)`` 僅供輸出。管線範本中繼資料。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.template_uri` 來自支援的範本登錄庫，將會填入相關欄位。
`scheduleName` `string` 僅供輸出。排程資源名稱。只有在管線是透過 Schedule API 建立時才會傳回。
`preflightValidations` `boolean` 選填。是否在建立作業前執行元件層級驗證。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。
`originalPipelineJobId` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。若此管線作業是先前管線作業的重新執行，則為原始管線作業 ID。
`pipelineTaskRerunConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineTaskRerunConfig`)`` 選填。管線作業中每個工作的重新執行設定。預設情況下，重新執行會：1. 使用與原始執行相同的輸入構件。2. 使用與原始執行相同的輸入參數。3. 略過原始執行中已成功的所有工作。4. 重新執行原始執行中未成功的所有工作。透過提供此欄位，使用者可以覆寫預設行為，並為每個工作指定重新執行設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "pipelineSpec": { object }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PipelineState`), "jobDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineJobDetail`) }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "labels": { string: string, ... }, "runtimeConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.RuntimeConfig`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "serviceAccount": string, "network": string, "reservedIpRanges": [ string ], "pscInterfaceConfig": { object (`PscInterfaceConfig`) }, "templateUri": string, "templateMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineTemplateMetadata`) }, "scheduleName": string, "preflightValidations": boolean, "satisfiesPzs": boolean, "satisfiesPzi": boolean, "originalPipelineJobId": string, "pipelineTaskRerunConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineTaskRerunConfig`) } ] } ``` |

### PipelineJobDetail

管線作業的執行階段詳細資訊。
欄位 `pipelineContext` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts#Context`)`` 僅供輸出。管線的內容。
`pipelineRunContext` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts#Context`)`` 僅供輸出。目前管線執行的內容。
`taskDetails[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineTaskDetail`)`` 僅供輸出。管線下工作的執行階段詳細資訊。

| JSON 表示法 |
|---|
| ``` { "pipelineContext": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts#Context`) }, "pipelineRunContext": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts#Context`) }, "taskDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineTaskDetail`) } ] } ``` |

### PipelineTaskDetail

工作執行的執行階段詳細資訊。
欄位 `taskId` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。系統產生的工作 ID。
`parentTaskId` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。若工作位於元件範圍內，則為父項工作的 ID。若工作位於根層級，則為空值。
`taskName` `string` 僅供輸出。使用者指定的工作名稱，定義於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.pipeline_spec`。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作開始的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。工作結束的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`executorDetail` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineTaskExecutorDetail`)`` 僅供輸出。詳細執行資訊。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.State`)`` 僅供輸出。工作的狀態。
`execution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions#Execution`)`` 僅供輸出。工作的執行中繼資料。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。工作執行期間發生的錯誤。只有在工作狀態為 FAILED 或 CANCELLED 時才會填入。
`pipelineTaskStatus[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineTaskStatus`)`` 僅供輸出。工作狀態清單。此欄位會記錄工作狀態隨時間的變化。
`inputs` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.ArtifactList`))`` 僅供輸出。工作的執行階段輸入構件。
`outputs` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.ArtifactList`))`` 僅供輸出。工作的執行階段輸出構件。
`taskUniqueName` `string` 僅供輸出。工作的唯一名稱。此欄位用於重新執行管線作業。Console UI 與 Agent Platform SDK 將支援觸發管線作業重新執行。此名稱是透過將所有父項工作名稱與工作名稱串連而成。例如，若名為 "child_task" 的工作有個名為 "parent_task_1" 的父項工作，而父項工作 1 有個名為 "parent_task_2" 的父項工作，則工作唯一名稱將為 "parent_task_2.parent_task_1.child_task"。

| JSON 表示法 |
|---|
| ``` { "taskId": string, "parentTaskId": string, "taskName": string, "createTime": string, "startTime": string, "endTime": string, "executorDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineTaskExecutorDetail`) }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.State`), "execution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions#Execution`) }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "pipelineTaskStatus": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineTaskStatus`) } ], "inputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.ArtifactList`) }, ... }, "outputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.ArtifactList`) }, ... }, "taskUniqueName": string } ``` |

### PipelineTaskExecutorDetail

管線執行器的執行階段詳細資訊。
欄位 `details` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`containerDetail` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.ContainerDetail`)`` 僅供輸出。容器執行器的詳細資訊。
`customJobDetail` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.CustomJobDetail`)`` 僅供輸出。自訂作業執行器的詳細資訊。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // details "containerDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.ContainerDetail`) }, "customJobDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.CustomJobDetail`) } // Union type } ``` |

### ContainerDetail

容器執行的詳細資訊。包含容器執行生命週期的作業名稱。
欄位 `mainJob` `string` 僅供輸出。主容器執行的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs#CustomJob` 名稱。
`preCachingCheckJob` `string` 僅供輸出。預先快取檢查容器執行的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs#CustomJob` 名稱。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.pipeline_spec` 在生命週期事件中指定 `pre_caching_check` hook，則會提供此作業。
`failedMainJobs[]` `string` 僅供輸出。先前失敗的主容器執行 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs#CustomJob` 名稱。清單包含所有嘗試，並依時間順序排列。
`failedPreCachingCheckJobs[]` `string` 僅供輸出。先前失敗的預先快取檢查容器執行 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs#CustomJob` 名稱。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.pipeline_spec` 在生命週期事件中指定 `pre_caching_check` hook，則會提供此作業。清單包含所有嘗試，並依時間順序排列。

| JSON 表示法 |
|---|
| ``` { "mainJob": string, "preCachingCheckJob": string, "failedMainJobs": [ string ], "failedPreCachingCheckJobs": [ string ] } ``` |

### CustomJobDetail

自訂作業執行器的詳細資訊。
欄位 `job` `string` 僅供輸出。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs#CustomJob` 的名稱。
`failedJobs[]` `string` 僅供輸出。先前失敗的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs#CustomJob` 名稱。清單包含所有嘗試，並依時間順序排列。

| JSON 表示法 |
|---|
| ``` { "job": string, "failedJobs": [ string ] } ``` |

### State

指定 TaskExecution 的狀態

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定。 |
| `PENDING` | 指定工作處於待處理狀態。 |
| `RUNNING` | 指定工作正在執行。 |
| `SUCCEEDED` | 指定工作已成功完成。 |
| `CANCEL_PENDING` | 指定工作取消處於待處理狀態。 |
| `CANCELLING` | 指定工作正在取消。 |
| `CANCELLED` | 指定工作已取消。 |
| `FAILED` | 指定工作失敗。 |
| `SKIPPED` | 指定工作因快取命中而略過。 |
| `NOT_TRIGGERED` | 指定工作未觸發，因為工作的觸發條件政策未獲滿足。觸發條件政策是在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.pipeline_spec` 的 `condition` 欄位中指定。 |

### PipelineTaskStatus

工作狀態的單一記錄。
欄位 `updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此狀態的更新時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.State`)`` 僅供輸出。工作的狀態。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。狀態期間發生的錯誤。當狀態為任何非最終狀態 (PENDING/RUNNING/CANCELLING) 或 FAILED 狀態時，可能會設定此欄位。若狀態為 FAILED，此處的錯誤是最終錯誤，不會重試。若狀態為非最終狀態，此錯誤表示正在重試的系統錯誤。

| JSON 表示法 |
|---|
| ``` { "updateTime": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.State`), "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } } ``` |

### ArtifactList

構件中繼資料清單。
欄位 `artifacts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts#Artifact`)`` 僅供輸出。構件中繼資料清單。

| JSON 表示法 |
|---|
| ``` { "artifacts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts#Artifact`) } ] } ``` |

### RuntimeConfig

PipelineJob 的執行階段設定。
欄位 `parameters
(deprecated)` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.Value`))``

> [!WARNING]
> This item is deprecated!

已淘汰。請改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.RuntimeConfig.FIELDS.parameter_values`。PipelineJob 的執行階段參數。這些參數會傳入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.pipeline_spec`，以在執行階段取代預留位置。此欄位適用於使用 `PipelineJob.pipeline_spec.schema_version` 2.0.0 或更低版本建置的管線，例如使用 Kubeflow Pipelines SDK 1.8 或更低版本建置的管線。
`gcsOutputDirectory` `string` 必填。Cloud Storage 儲存桶中的路徑，將視為管線的根輸出目錄。系統會使用它來產生輸出構件的路徑。構件路徑是以下列子路徑模式產生：`{job_id}/{taskId}/{outputKey}`，位於指定的輸出目錄之下。此管線中指定的服務帳戶必須具備此儲存桶的 `storage.objects.get` 與 `storage.objects.create` 權限。
`parameterValues` ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` PipelineJob 的執行階段參數。這些參數會傳入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.pipeline_spec`，以在執行階段取代預留位置。此欄位適用於使用 `PipelineJob.pipeline_spec.schema_version` 2.1.0 建置的管線，例如使用 Kubeflow Pipelines SDK 1.9 或更高版本以及 v2 DSL 建置的管線。
`failurePolicy` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineFailurePolicy`)`` 代表管線的失敗政策。目前，管線的預設行為是管線會繼續執行，直到沒有更多工作可以執行為止，也就是 PIPELINE_FAILURE_POLICY_FAIL_SLOW。不過，若管線設定為 PIPELINE_FAILURE_POLICY_FAIL_FAST，當某個工作失敗時，管線會停止排程任何新工作。任何已排程的工作會繼續執行至完成。
`inputArtifacts` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.InputArtifact`))`` PipelineJob 的執行階段構件。鍵為輸入構件名稱，值為 InputArtifact 其中之一。
`defaultRuntime` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.DefaultRuntime`)`` 選填。PipelineJob 的預設執行階段。若未設定，會使用 Standard Vertex Custom Job（<https://cloud.google.com/vertex-ai/docs/training/overview>）做為執行階段。若已設定，除非工作是 GCPC 自訂作業元件（<https://cloud.google.com/vertex-ai/docs/pipelines/customjob-component>）型工作，否則所有管線工作都會在預設執行階段上執行。若工作是以 GCPC 自訂作業元件為基礎，則僅會依據元件的設定執行。

| JSON 表示法 |
|---|
| ``` { "parameters": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.Value`) }, ... }, "gcsOutputDirectory": string, "parameterValues": { string: value, ... }, "failurePolicy": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PipelineFailurePolicy`), "inputArtifacts": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.InputArtifact`) }, ... }, "defaultRuntime": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.DefaultRuntime`) } } ``` |

### Value

value 是欄位的值。
欄位 `value` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`intValue` `string (https://developers.google.com/discovery/v1/type-format format)` 整數值。
`doubleValue` `number` 雙精度浮點數值。
`stringValue` `string` 字串值。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // value "intValue": string, "doubleValue": number, "stringValue": string // Union type } ``` |

### PipelineFailurePolicy

代表管線的失敗政策。目前，管線的預設行為是管線會繼續執行，直到沒有更多工作可以執行為止，也就是 PIPELINE_FAILURE_POLICY_FAIL_SLOW。不過，若管線設定為 PIPELINE_FAILURE_POLICY_FAIL_FAST，當某個工作失敗時，管線會停止排程任何新工作。任何已排程的工作會繼續執行至完成。

| 列舉 ||
|---|---|
| `PIPELINE_FAILURE_POLICY_UNSPECIFIED` | 預設值，遵循緩慢失敗行為。 |
| `PIPELINE_FAILURE_POLICY_FAIL_SLOW` | 表示管線應繼續執行，直到所有可能的工作皆已排程並完成。 |
| `PIPELINE_FAILURE_POLICY_FAIL_FAST` | 表示管線應在某個工作失敗後停止排程新工作。 |

### InputArtifact

輸入構件的類型。
欄位 `kind` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`artifactId` `string` 來自 MLMD 的構件資源 ID，即構件資源名稱的最後一部分：`projects/{project}/locations/{location}/metadataStores/default/artifacts/{artifactId}`。構件必須與管線位於相同的專案、位置與預設中繼資料存放區。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // kind "artifactId": string // Union type } ``` |

### DefaultRuntime

PipelineJob 的預設執行階段。
欄位 `runtime_detail` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`persistentResourceRuntimeDetail` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PersistentResourceRuntimeDetail`)`` 以持續性資源為基礎的執行階段詳細資訊。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // runtime_detail "persistentResourceRuntimeDetail": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.PersistentResourceRuntimeDetail`) } // Union type } ``` |

### PersistentResourceRuntimeDetail

以持續性資源為基礎的執行階段詳細資訊。如需持續性資源的詳細資訊，請參閱 <https://cloud.google.com/vertex-ai/docs/training/persistent-resource-overview>
欄位 `persistentResourceName` `string` 持續性資源名稱。格式：`projects/{project}/locations/{location}/persistentResources/{persistentResource}`
`taskResourceUnavailableWaitTimeMs` `string (https://developers.google.com/discovery/v1/type-format format)` 管線工作等待指定持續性資源提供所需 CPU、記憶體或加速器資源的最長時間。預設等待時間為 0。
`taskResourceUnavailableTimeoutBehavior` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.TaskResourceUnavailableTimeoutBehavior`)`` 指定逾時時要採取的行為。

| JSON 表示法 |
|---|
| ``` { "persistentResourceName": string, "taskResourceUnavailableWaitTimeMs": string, "taskResourceUnavailableTimeoutBehavior": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.TaskResourceUnavailableTimeoutBehavior`) } ``` |

### TaskResourceUnavailableTimeoutBehavior

用於指定逾時時要採取之行為的列舉。

| 列舉 ||
|---|---|
| `TASK_RESOURCE_UNAVAILABLE_TIMEOUT_BEHAVIOR_UNSPECIFIED` | 未指定。行為與 `FAIL` 相同。 |
| `FAIL` | 若逾時，工作失敗。 |
| `FALL_BACK_TO_ON_DEMAND` | 若逾時，改回隨需執行。 |
### PipelineTemplateMetadata

若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.template_uri` 來自支援的範本登錄庫，則為管線範本中繼資料。目前唯一支援的登錄庫是 Artifact Registry。
欄位 `version` `string` Artifact Registry 中的 versionName。

若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.FIELDS.template_uri` 來自支援的範本登錄庫，輸出中一定會呈現此欄位。

格式為 "sha256:abcdef123456..."。

| JSON 表示法 |
|---|
| ``` { "version": string } ``` |

### PipelineTaskRerunConfig

使用者提供的重新執行設定，用於提交重新執行的 PipelineJob。其中包括：1. 要重新執行的工作 2. 使用者覆寫的輸入參數與構件。
欄位 `taskId` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。系統產生的工作 ID。取自原始執行。
`taskName` `string` 選填。工作的名稱。
`inputs` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.Inputs`)`` 選填。使用者覆寫的工作執行階段輸入。
`skipTask` `boolean` 選填。是否略過此工作。預設值為 False。
`skipDownstreamTasks` `boolean` 選填。是否略過下游工作。預設值為 False。

| JSON 表示法 |
|---|
| ``` { "taskId": string, "taskName": string, "inputs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.Inputs`) }, "skipTask": boolean, "skipDownstreamTasks": boolean } ``` |

### Inputs

工作的執行階段輸入資料。
欄位 `artifacts` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.ArtifactList_1`))`` 選填。輸入構件。
`parameterValues` ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 選填。輸入參數。

| JSON 表示法 |
|---|
| ``` { "artifacts": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.ArtifactList_1`) }, ... }, "parameterValues": { string: value, ... } } ``` |

### ArtifactList

構件中繼資料清單。
欄位 `artifacts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.RuntimeArtifact`)`` 選填。構件中繼資料清單。

| JSON 表示法 |
|---|
| ``` { "artifacts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.RuntimeArtifact`) } ] } ``` |

### RuntimeArtifact

執行階段構件的定義。
欄位 `name` `string` 構件的名稱。
`type` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.ArtifactTypeSchema`)`` 構件的類型。
`uri` `string` 構件的 URI。
`properties
(deprecated)` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.Value`))``

> [!WARNING]
> This item is deprecated!

構件的屬性。已淘汰。請改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.RuntimeArtifact.FIELDS.metadata`。
`customProperties
(deprecated)` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.Value`))``

> [!WARNING]
> This item is deprecated!

構件的自訂屬性。已淘汰。請改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.RuntimeArtifact.FIELDS.metadata`。
`metadata` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 構件的屬性。

| JSON 表示法 |
|---|
| ``` { "name": string, "type": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.ArtifactTypeSchema`) }, "uri": string, "properties": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.Value`) }, ... }, "customProperties": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob.Value`) }, ... }, "metadata": { object } } ``` |

### ArtifactTypeSchema

MLMD 中構件類型的定義。
欄位 `schemaVersion` `string` 構件的結構描述版本。若未設定此值，預設為系統中的最新版本。
欄位 `kind` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`schemaTitle` `string` 類型的名稱。標題格式必須為：`<namespace>.<title>`。範例：- `aiplatform.Model` - `acme.CustomModel` 設定此欄位時，類型必須已預先在 MLMD 存放區中登錄。
`schemaUri
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

指向存放於 Cloud Storage 上的 YAML 檔案，描述該格式。已淘汰。請改用 \[PipelineArtifactTypeSchema.schema_title\]\[\] 或 \[PipelineArtifactTypeSchema.instance_schema\]\[\]。
`instanceSchema` `string` 包含原始 YAML 字串，描述該類型屬性的格式。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "schemaVersion": string, // kind "schemaTitle": string, "schemaUri": string, "instanceSchema": string // Union type } ``` |
| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/batchCancel` | 批次取消 PipelineJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/batchDelete` | 批次刪除 PipelineJob 作業是不可分割的。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/cancel` | 取消 PipelineJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/create` | 建立 PipelineJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/delete` | 刪除 PipelineJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/get` | 取得 PipelineJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/list` | 列出某個位置中的 PipelineJob。 |
