---
title: "資源：NasJob"
original_title: "Resource: NasJob"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：NasJob

代表一項神經架構搜尋（NAS）作業。
欄位 `name` `string` 僅供輸出。NasJob 的資源名稱。
`displayName` `string` 必填。NasJob 的顯示名稱。名稱最長可為 128 個字元，可由任何 UTF-8 字元組成。
`nasJobSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#NasJobSpec`)`` 必填。NasJob 的規格。
`nasJobOutput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#NasJobOutput`)`` 僅供輸出。NasJob 的輸出。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState`)`` 僅供輸出。作業的詳細狀態。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。NasJob 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。NasJob 首次進入 `JOB_STATE_RUNNING` 狀態的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。NasJob 進入下列任一狀態的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。NasJob 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。僅在作業狀態為 JOB_STATE_FAILED 或 JOB_STATE_CANCELLED 時填入。
`labels` `map (key: string, value: string)` 用於組織 NasJobs 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` NasJob 的客戶自管加密金鑰選項。若設定此項目，NasJob 建立的所有資源都將使用提供的加密金鑰加密。
`enableRestrictedImageTraining
(deprecated)` `boolean`

> [!WARNING]
> This item is deprecated!

選填。為租戶專案啟用自訂模型訓練與受限圖片訓練的分離。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "nasJobSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#NasJobSpec`) }, "nasJobOutput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#NasJobOutput`) }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState`), "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "labels": { string: string, ... }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, "enableRestrictedImageTraining": boolean, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## NasJobSpec

代表 NasJob 的規格。
欄位 `resumeNasJobId` `string` 位於相同 Project 與 Location 的現有 NasJob 的 ID，將用於繼續搜尋。searchSpaceSpec 與 nas_algorithm_spec 取自先前的 NasJob，因此不應再為此 NasJob 提供這些欄位。
`searchSpaceSpec` `string` 定義神經架構搜尋（NAS）的搜尋空間。
`nas_algorithm_spec` `Union type` 神經架構搜尋（NAS）演算法規格。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `multiTrialAlgorithmSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#MultiTrialAlgorithmSpec`)`` 多試驗演算法的規格。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "resumeNasJobId": string, "searchSpaceSpec": string, // nas_algorithm_spec "multiTrialAlgorithmSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#MultiTrialAlgorithmSpec`) } // Union type } ``` |

## MultiTrialAlgorithmSpec

多試驗神經架構搜尋（NAS）的規格。
欄位 `multiTrialAlgorithm` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#MultiTrialAlgorithm`)`` 多試驗神經架構搜尋（NAS）演算法類型。預設為 `REINFORCEMENT_LEARNING`。
`metric` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#MetricSpec`)`` NAS 作業的指標規格。此欄位的驗證是在 `multiTrialAlgorithmSpec` 欄位進行。
`searchTrialSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#SearchTrialSpec`)`` 必填。搜尋試驗的規格。
`trainTrialSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#TrainTrialSpec`)`` 訓練試驗的規格。每搜尋 M \[TrainTrialSpec.frequency\] 個試驗，便會針對前 N \[TrainTrialSpec.max_parallel_trial_count\] 個搜尋試驗進行訓練。

| JSON 表示法 |
|---|
| ``` { "multiTrialAlgorithm": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#MultiTrialAlgorithm`), "metric": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#MetricSpec`) }, "searchTrialSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#SearchTrialSpec`) }, "trainTrialSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#TrainTrialSpec`) } } ``` |

## MultiTrialAlgorithm

可用的多試驗演算法類型。

| 列舉 ||
|---|---|
| `MULTI_TRIAL_ALGORITHM_UNSPECIFIED` | 預設為 `REINFORCEMENT_LEARNING`。 |
| `REINFORCEMENT_LEARNING` | 適用於多試驗神經架構搜尋（NAS）的強化學習演算法。 |
| `GRID_SEARCH` | 適用於多試驗神經架構搜尋（NAS）的網格搜尋演算法。 |

## MetricSpec

代表要最佳化的指標。
欄位 `metricId` `string` 必填。指標的 ID。不得包含空格。
`goal` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#GoalType`)`` 必填。指標的最佳化目標。

| JSON 表示法 |
|---|
| ``` { "metricId": string, "goal": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#GoalType`) } ``` |

## GoalType

可用的最佳化目標類型。

| 列舉 ||
|---|---|
| `GOAL_TYPE_UNSPECIFIED` | 目標類型將預設為最大化。 |
| `MAXIMIZE` | 將目標指標最大化。 |
| `MINIMIZE` | 將目標指標最小化。 |

## SearchTrialSpec

代表搜尋試驗的規格。
欄位 `searchTrialJobSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec`)`` 必填。搜尋試驗作業的規格。所有搜尋試驗均適用相同的規格。
`maxTrialCount` `integer` 必填。要執行的神經架構搜尋（NAS）試驗數量上限。
`maxParallelTrialCount` `integer` 必填。要平行執行的試驗數量上限。
`maxFailedTrialCount` `integer` 在 NasJob 失敗之前需要看到的失敗試驗數量。

若設為 0，Agent Platform 會決定在整個作業失敗之前必須失敗的試驗數量。

| JSON 表示法 |
|---|
| ``` { "searchTrialJobSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec`) }, "maxTrialCount": integer, "maxParallelTrialCount": integer, "maxFailedTrialCount": integer } ``` |

## TrainTrialSpec

代表訓練試驗的規格。
欄位 `trainTrialJobSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec`)`` 必填。訓練試驗作業的規格。所有訓練試驗均適用相同的規格。
`maxParallelTrialCount` `integer` 必填。要平行執行的試驗數量上限。
`frequency` `integer` 必填。開始訓練階段的搜尋試驗頻率。每搜尋 M \[TrainTrialSpec.frequency\] 個試驗，便會針對前 N \[TrainTrialSpec.max_parallel_trial_count\] 個搜尋試驗進行訓練。

| JSON 表示法 |
|---|
| ``` { "trainTrialJobSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec`) }, "maxParallelTrialCount": integer, "frequency": integer } ``` |

## NasJobOutput

代表 uCAIP NasJob 的輸出。
欄位 `output` `Union type` 此神經架構搜尋（NAS）作業的輸出。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `multiTrialJobOutput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#MultiTrialJobOutput`)`` 僅供輸出。此多試驗神經架構搜尋（NAS）作業的輸出。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // output "multiTrialJobOutput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#MultiTrialJobOutput`) } // Union type } ``` |

## MultiTrialJobOutput

多試驗神經架構搜尋（NAS）作業的輸出。
欄位 `searchTrials[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`)`` 僅供輸出。於搜尋階段啟動的 NasTrial 清單。
`trainTrials[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`)`` 僅供輸出。於訓練階段啟動的 NasTrial 清單。

| JSON 表示法 |
|---|
| ``` { "searchTrials": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`) } ], "trainTrials": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`) } ] } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs/cancel` | 取消 NasJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs/create` | 建立 NasJob |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs/delete` | 刪除 NasJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs/get` | 取得 NasJob |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs/list` | 列出某 Location 中的 NasJobs。 |
