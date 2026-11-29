---
title: "方法：projects.locations.environments.list"
original_title: "Method: projects.locations.environments.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/list"
lastmod: "2026-10-05T21:30:16+00:00"
---

列出專案中的環境。

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{parent}/environments`

### 路徑參數

| Parameters ||
|---|---|
| `parent` | `string` 必填。格式：`projects/{projectId}/locations/{location}` 在指定的資源 `parent` 上需要具備下列 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.environments.list` |

### 查詢參數

| Parameters ||
|---|---|
| `pageSize` | `integer` 清單呼叫可傳回的最大數量。 |
| `pageToken` | `string` 先前傳回的頁面 token，可用來從上次的結果繼續列出。 |

### 請求主體

請求主體必須為空。

### 回應主體

列出環境的回應。

若成功，回應主體包含具有下列結構的資料：

| JSON representation |
|---|
| ``` { "environments": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments#Environment`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

| Fields ||
|---|---|
| `environments[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments#Environment`)`` 傳回的環境清單。 |
| `nextPageToken` | `string` 可在下一次清單呼叫中用來從上次的結果繼續列出的頁面 token。 |
| `unreachable[]` | `string` 無法連線的位置。 |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp).