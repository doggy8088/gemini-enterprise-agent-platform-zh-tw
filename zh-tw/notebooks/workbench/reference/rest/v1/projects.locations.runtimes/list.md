---
title: "列出 Runtime"
original_title: "list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/list"
lastmod: "2026-10-05T21:23:40+00:00"
---

列出指定專案與位置中的 Runtime。

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{parent}/runtimes`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。格式：`parent=projects/{projectId}/locations/{location}` 在指定資源 `parent` 上進行授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.runtimes.list` |

### 查詢參數

| 參數 ||
|---|---|
| `pageSize` | `integer` 清單呼叫的最大回傳筆數。 |
| `pageToken` | `string` 可用來從上一個結果繼續列出的先前回傳分頁 token。 |
| `orderBy` | `string` 選填。排序結果。支援的值為 "name"、"name desc" 或 ""（未排序）。 |
| `filter` | `string` 選填。清單篩選條件。 |

### 請求主體

請求主體必須為空。

### 回應主體

回應列出受管筆記本 Runtime 的結果。

若成功，回應主體包含具有下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "runtimes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Runtime`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

| 欄位 ||
|---|---|
| `runtimes[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Runtime`)`` 回傳的 Runtime 清單。 |
| `nextPageToken` | `string` 可在下一次清單呼叫中用來從上一個結果繼續列出的分頁 token。 |
| `unreachable[]` | `string` 無法連線的位置。例如：`['us-west1', 'us-central1']`。ListRuntimesResponse 只會包含 runtimes 或 unreachables， |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
