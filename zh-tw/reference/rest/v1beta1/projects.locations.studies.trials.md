---
title: "REST 資源：projects.locations.studies.trials"
original_title: "REST Resource: projects.locations.studies.trials"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials"
lastmod: "2026-06-09T17:57:11+00:00"
---

# REST 資源：projects.locations.studies.trials

## 資源：Trial

代表 Trial 的訊息。Trial 包含一組已評估或將評估的獨特 Parameters，以及執行 Trial 所取得的目標指標。
欄位 `name` `string` 僅供輸出。服務指派的 Trial 資源名稱。
`id` `string` 僅供輸出。服務指派的 Trial 識別碼。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.State`)`` 僅供輸出。Trial 的詳細狀態。
`parameters[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Parameter`)`` 僅供輸出。Trial 的參數。
`finalMeasurement` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Measurement`)`` 僅供輸出。包含目標值的最終量測結果。
`measurements[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Measurement`)`` 僅供輸出。量測結果清單，依其衍生元組 (steps, elapsedDuration) 以嚴格字典順序排列。這些量測結果用於提前停止運算。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Trial 開始的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Trial 狀態變更為 `SUCCEEDED` 或 `INFEASIBLE` 的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`clientId` `string` 僅供輸出。最初要求此 Trial 的用戶端識別碼。每個用戶端都以唯一的 clientId 識別。當用戶端要求建議時，Agent Platform Vizier 會為其指派一個 Trial。用戶端應評估該 Trial、將其完成，並回報給 Agent Platform Vizier。若同一 clientId 在 Trial 完成前再次要求建議，會傳回相同的 Trial。具有不同 client_ids 的多個用戶端可以同時要求建議，每個用戶端都會取得自己的 Trial。
`infeasibleReason` `string` 僅供輸出。描述 Trial 為何不可行的人類可讀字串。僅在 Trial 狀態為 `INFEASIBLE` 時才會設定此欄位。
`customJob` `string` 僅供輸出。與 Trial 連結的 CustomJob 名稱。針對 HyperparameterTuningJob 的 Trial 設定此欄位。
`webAccessUris` `map (key: string, value: string)` 僅供輸出。可存取[互動式殼層](https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell)的 URI（每個訓練節點一個 URI）。僅在 Trial 屬於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.hyperparameterTuningJobs#HyperparameterTuningJob` 且該作業的 `trialJobSpec.enable_web_access` 欄位為 `true`。

鍵是 Trial 所用每個節點的名稱；例如，主要節點為 `workerpool0-0`、第二個工作站集區的第一個節點為 `workerpool1-0`，第二個工作站集區的第二個節點為 `workerpool1-1`。

值是每個節點互動式殼層的 URI。

| JSON 表示法 |
|---|
| ``` { "name": string, "id": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.State`), "parameters": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Parameter`) } ], "finalMeasurement": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Measurement`) }, "measurements": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Measurement`) } ], "startTime": string, "endTime": string, "clientId": string, "infeasibleReason": string, "customJob": string, "webAccessUris": { string: string, ... } } ``` |

### 狀態

描述 Trial 的狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | Trial 狀態未指定。 |
| `REQUESTED` | 表示已要求特定的 Trial，但服務尚未提出建議。 |
| `ACTIVE` | 表示 Trial 已獲建議。 |
| `STOPPING` | 表示 Trial 應依服務指示停止。 |
| `SUCCEEDED` | 表示 Trial 已成功完成。 |
| `INFEASIBLE` | 表示不應再次嘗試 Trial。當 Trial 已完成但缺少 finalMeasurement 時，服務會將 Trial 設為 INFEASIBLE。 |

### Parameter

代表要調整的參數的訊息。
欄位 `parameterId` `string` 僅供輸出。參數的 ID。參數應定義於 `StudySpec's Parameters`.
`value` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 僅供輸出。參數的值。若 StudySpec 中定義的參數類型為 'INTEGER'、'DOUBLE' 或 'DISCRETE'，會設定 `numberValue`。若 StudySpec 中定義的參數類型為 'CATEGORICAL'，會設定 `stringValue`。

| JSON 表示法 |
|---|
| ``` { "parameterId": string, "value": value } ``` |

### Measurement

代表 Trial 量測結果的訊息。量測結果包含使用建議的超參數值執行 Trial 所取得的指標。
欄位 `elapsedDuration` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 僅供輸出。Trial 執行至此量測結果記錄時點為止的時間。

以秒為單位的持續時間，最多可有九位小數位數，結尾為 '`s`'. 範例：`"3.5s"`.
`stepCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。機器學習模型已訓練的步數。 不得為負數。
`metrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Metric`)`` 僅供輸出。使用建議的參數值評估目標函式所取得的指標清單。

| JSON 表示法 |
|---|
| ``` { "elapsedDuration": string, "stepCount": string, "metrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Metric`) } ] } ``` |

### Metric

代表量測結果中指標的訊息。
欄位 `metricId` `string` 僅供輸出。指標的 ID。 指標應定義於 `StudySpec's Metrics`.
`value` `number` 僅供輸出。此指標的值。

| JSON 表示法 |
|---|
| ``` { "metricId": string, "value": number } ``` |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/addTrialMeasurement` | 為 Trial 新增目標指標的量測結果。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/checkTrialEarlyStoppingState` | 檢查 Trial 是否應停止。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/complete` | 將 Trial 標示為完成。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/create` | 將使用者提供的 Trial 新增至 Study。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/delete` | 刪除 Trial。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/get` | 取得 Trial。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/list` | 列出與 Study 相關的 Trial。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/listOptimalTrials` | 列出多目標 Study 的 Pareto 最佳 Trial，或單目標 Study 的最佳 Trial。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/stop` | 停止 Trial。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/suggest` | 將一或多個 Trial 新增至 Study，其參數值由 Agent Platform Vizier 建議。 |