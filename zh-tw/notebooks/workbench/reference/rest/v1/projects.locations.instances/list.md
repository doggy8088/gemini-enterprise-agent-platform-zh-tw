---
title: "方法：projects.locations.instances.list"
original_title: "Method: projects.locations.instances.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/list"
lastmod: "2026-10-05T21:31:41+00:00"
---

列出指定專案與位置中的執行個體。

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{parent}/instances`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。格式：`parent=projects/{projectId}/locations/{location}` 在指定的資源 `parent` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.list` |

### 查詢參數

| 參數 ||
|---|---|
| `pageSize` | `integer` 清單呼叫的最大回傳大小。 |
| `pageToken` | `string` 先前回傳的分頁 token，可用來從上次結果繼續列出。 |
| `orderBy` | `string` 選填。排序結果。支援的值為 "name"、"name desc" 或 ""（未排序）。 |
| `filter` | `string` 選填。清單篩選條件。 |

### 請求主體

請求主體必須為空白。

### 回應主體

列出筆記本執行個體的回應。

若成功，回應主體包含的資料結構如下：

| JSON 表示法 |
|---|
| ``` { "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Instance`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

| 欄位 ||
|---|---|
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Instance`)`` 回傳的執行個體清單。 |
| `nextPageToken` | `string` 分頁 token，可用來在下一次清單呼叫中從上次結果繼續列出。 |
| `unreachable[]` | `string` 無法連線的位置。例如：`['us-west1-a', 'us-central1-b']`。ListInstancesResponse 只會包含執行個體或無法連線的位置其中之一， |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
