---
title: "REST 資源：projects.locations.schedules"
original_title: "REST Resource: projects.locations.schedules"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules"
lastmod: "2026-06-09T17:57:20+00:00"
---

# REST 資源：projects.locations.schedules

## 資源：Schedule

排程的定義。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules#State`), "cronSchedule": string, "timeZone": string, "createTime": string, "updateTime": string, "executionTemplate": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate`) }, "recentExecutions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions#Execution`) } ] } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。此排程的名稱。格式：`projects/{projectId}/locations/{location}/schedules/{scheduleId}` |
| `displayName` | `string` 僅供輸出。用於使用者介面用途的顯示名稱。名稱只能包含英數字元、連字號 `-` 與底線 `_`。 |
| `description` | `string` 此環境的簡要說明。 |
| `state` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules#State`)`` |
| `cronSchedule` | `string` 工作執行的 Cron-tab 格式排程。格式：分鐘、小時、月份中的日期、月份、星期，例如 `0 0 * * WED` = 每週三。更多範例：<https://crontab.guru/examples.html> |
| `timeZone` | `string` cronSchedule 所依據的時區。此欄位的值必須是 tz 資料庫中的時區名稱。TZ 資料庫：<https://en.wikipedia.org/wiki/List_of_tz_database_time_zones> 請注意，部分時區包含日光節約時間的規定。日光節約時間的規則由所選的 tz 決定。若為 UTC，請使用字串 "utc"。如果未指定時區，預設將為 UTC（亦稱為 GMT）。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此排程建立的時間。使用 RFC 3339，產生的輸出一定會以 Z 為標準化時區，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的時區偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此排程上次更新的時間。使用 RFC 3339，產生的輸出一定會以 Z 為標準化時區，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的時區偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `executionTemplate` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate`)`` 與此排程對應的筆記本執行範本。 |
| `recentExecutions[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions#Execution`)`` 僅供輸出。此排程觸發的最近執行作業名稱及其對應狀態。 |

## 狀態

工作的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定狀態。 |
| `ENABLED` | 工作正常執行中。 |
| `PAUSED` | 工作已被使用者暫停，不會執行。使用者可以使用 [Cloud Scheduler](https://cloud.google.com/scheduler/docs/creating#pause) 刻意暫停工作。 |
| `DISABLED` | 工作因錯誤而被系統停用。使用者無法直接將工作設為停用。 |
| `UPDATE_FAILED` | 因 [CloudScheduler.UpdateJob](https://cloud.google.com/scheduler/docs/creating#edit) 操作失敗而產生的工作狀態。若要讓工作從此狀態復原，請重試 [CloudScheduler.UpdateJob](https://cloud.google.com/scheduler/docs/creating#edit)，直到收到成功的回應為止。 |
| `INITIALIZING` | 排程資源建立中。 |
| `DELETING` | 排程資源刪除中。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/create` | 在指定的專案與位置中建立新的排程筆記本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/delete` | 刪除排程及其所有底層工作 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/get` | 取得排程的詳細資料 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/list` | 列出指定專案與位置中的排程。 |
