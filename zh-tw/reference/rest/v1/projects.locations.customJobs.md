---
title: "REST 資源：projects.locations.customJobs"
original_title: "REST Resource: projects.locations.customJobs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs"
lastmod: "2026-06-09T17:56:58+00:00"
---

# REST 資源：projects.locations.customJobs

## 資源：CustomJob

代表執行自訂工作負載（例如 Docker 容器或 Python 套件）的作業。自訂作業可以有多個工作站池，每個工作站池可以有自己的機器與輸入規格。自訂作業一旦進入終端狀態（失敗或成功），就會被清理。
欄位 `name` `string` 僅供輸出。自訂作業的資源名稱。
`displayName` `string` 必填。自訂作業的顯示名稱。名稱長度最多可達 128 個字元，可由任何 UTF-8 字元組成。
`jobSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec`)`` 必填。作業規格。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState`)`` 僅供輸出。作業的詳細狀態。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。自訂作業建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。自訂作業首次進入 `JOB_STATE_RUNNING` 狀態的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。自訂作業進入下列任一狀態的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。自訂作業最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。只有在作業狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時才會填入。
`labels` `map (key: string, value: string)` 用於整理自訂作業的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

如需標籤的更多資訊與範例，請參閱 <https://goo.gl/xmQnxf>。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` 自訂作業的客戶自管加密金鑰選項。如果已設定此項目，則自訂作業建立的所有資源都會使用提供的加密金鑰進行加密。
`webAccessUris` `map (key: string, value: string)` 僅供輸出。用於存取[互動式殼層](https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell)的 URI（每個訓練節點一個 URI）。只有在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#FIELDS.enable_web_access` 為 `true` 時才可用。

鍵是訓練作業中每個節點的名稱；例如，主要節點為 `workerpool0-0`，第二個工作站池的第一個節點為 `workerpool1-0`，第二個工作站池的第二個節點為 `workerpool1-1`。

值是每個節點互動式殼層的 URI。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "jobSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec`) }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState`), "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "labels": { string: string, ... }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, "webAccessUris": { string: string, ... }, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs/cancel` | 取消自訂作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs/create` | 建立自訂作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs/delete` | 刪除自訂作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs/get` | 取得自訂作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs/list` | 列出某個位置中的自訂作業。 |
