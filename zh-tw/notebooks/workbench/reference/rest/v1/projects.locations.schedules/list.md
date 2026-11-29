---
title: "方法：projects.locations.schedules.list"
original_title: "Method: projects.locations.schedules.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/list"
lastmod: "2026-10-05T21:17:36+00:00"
---

列出指定專案與位置中的排程。

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{parent}/schedules`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。格式：`parent=projects/{projectId}/locations/{location}` 授權時，指定的資源 `parent` 需要具備下列 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.schedules.list` |

### 查詢參數

| 參數 ||
|---|---|
| `pageSize` | `integer` 清單呼叫可傳回的數量上限。 |
| `pageToken` | `string` 先前傳回的分頁 token，可用於從上一個結果繼續列出。 |
| `filter` | `string` 套用至結果排程的篩選條件。 |
| `orderBy` | `string` 用來排序結果的欄位。 |

### 請求主體

請求主體必須為空。

### 回應主體

列出已排程筆記本工作時的回應。

如果成功，回應主體會包含下列結構的資料：

| JSON representation |
|---|
| ``` { "schedules": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules#Schedule`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

| Fields ||
|---|---|
| `schedules[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules#Schedule`)`` 傳回的執行個體清單。 |
| `nextPageToken` | `string` 分頁 token，可用於在下一次清單呼叫中從上一個結果繼續列出。 |
| `unreachable[]` | `string` 無法連線的排程。例如：['projects/{projectId}/location/{location}/schedules/monthly_digest', 'projects/{projectId}/location/{location}/schedules/weekly_sentiment'] |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。