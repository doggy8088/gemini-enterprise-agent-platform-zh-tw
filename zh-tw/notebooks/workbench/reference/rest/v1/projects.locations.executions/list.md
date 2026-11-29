---
title: "列出執行作業"
original_title: "list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/list"
lastmod: "2026-10-05T21:29:47+00:00"
---

列出指定專案與位置中的執行作業

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{parent}/executions`

### 路徑參數

| Parameters ||
|---|---|
| `parent` | `string` 必要。格式：`parent=projects/{projectId}/locations/{location}` 在指定的資源 `parent` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.executions.list` |

### 查詢參數

| Parameters ||
|---|---|
| `pageSize` | `integer` 清單呼叫的最大回傳大小。 |
| `pageToken` | `string` 先前回傳的 page token，可用於從上次結果繼續列出。 |
| `filter` | `string` 套用至結果執行作業的篩選器。目前僅支援依指定的 `scheduleId` 篩選執行作業。格式：`scheduleId=<Schedule_ID>` |
| `orderBy` | `string` 依欄位排序。 |

### 請求主體

請求主體必須為空。

### 回應主體

列出已排程筆記本執行作業的回應

如果成功，回應主體包含具有下列結構的資料：

| JSON representation |
|---|
| ``` { "executions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions#Execution`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

| Fields ||
|---|---|
| `executions[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions#Execution`)`` 回傳的執行個體清單。 |
| `nextPageToken` | `string` page token，可用於在下一次清單呼叫中從上次結果繼續列出。 |
| `unreachable[]` | `string` 無法連繫的執行作業 ID。例如： ['projects/{projectId}/location/{location}/executions/imagenet_test1', 'projects/{projectId}/location/{location}/executions/classifier_train1'] |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。