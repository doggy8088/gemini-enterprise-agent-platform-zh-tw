---
title: "REST 資源：projects.locations.hyperparameterTuningJobs"
original_title: "REST Resource: projects.locations.hyperparameterTuningJobs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs"
lastmod: "2026-06-09T17:56:22+00:00"
---

# REST 資源：projects.locations.hyperparameterTuningJobs

## 資源：HyperparameterTuningJob

代表超參數調校作業。超參數調校作業具有 Study 規格，以及多個具有相同 CustomJob 規格的 CustomJob。
欄位 `name` `string` 僅供輸出。超參數調校作業的資源名稱。
`displayName` `string` 必填。超參數調校作業的顯示名稱。名稱長度最多可達 128 個字元，可由任何 UTF-8 字元組成。
`studySpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec`)`` 必填。超參數調校作業的 Study 設定。
`maxTrialCount` `integer` 必填。所需的 Trial 總數。
`parallelTrialCount` `integer` 必填。所需的平行執行 Trial 數量。
`maxFailedTrialCount` `integer` 在超參數調校作業失敗之前，需要看到的失敗 Trial 數量。

若設為 0，Agent Platform 會決定在整個作業失敗之前，必須有多少個 Trial 失敗。
`trialJobSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec`)`` 必填。Trial 作業的規格。相同的規格適用於所有 Trial 中建立的 CustomJob。
`trials[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies.trials#Trial`)`` 僅供輸出。超參數調校作業的 Trial。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState`)`` 僅供輸出。作業的詳細狀態。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。超參數調校作業建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。超參數調校作業首次進入 `JOB_STATE_RUNNING` 狀態的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。超參數調校作業進入下列任一狀態的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。超參數調校作業最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。只有在作業狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時才會填入。
`labels` `map (key: string, value: string)` 用於整理超參數調校作業的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

如需標籤的更多資訊與範例，請參閱 <https://goo.gl/xmQnxf>。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` 超參數調校作業的客戶自管加密金鑰選項。如果已設定此項目，則超參數調校作業建立的所有資源都會使用提供的加密金鑰進行加密。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "studySpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec`) }, "maxTrialCount": integer, "parallelTrialCount": integer, "maxFailedTrialCount": integer, "trialJobSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec`) }, "trials": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies.trials#Trial`) } ], "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState`), "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "labels": { string: string, ... }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/cancel` | 取消超參數調校作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/create` | 建立超參數調校作業 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/delete` | 刪除超參數調校作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/get` | 取得超參數調校作業 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/list` | 列出某個位置中的超參數調校作業。 |
