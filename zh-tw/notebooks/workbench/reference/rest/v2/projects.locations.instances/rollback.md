---
title: "方法：projects.locations.instances.rollback"
original_title: "Method: projects.locations.instances.rollback"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/rollback"
lastmod: "2026-10-05T21:20:31+00:00"
---

將筆記本執行個體回復到先前的版本。

### HTTP 請求

`POST https://notebooks.googleapis.com/v2/{name}:rollback`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式： `projects/{projectId}/locations/{location}/instances/{instanceId}` 針對指定的資源 `name`，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.rollback` |

### 請求主體

請求主體包含以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "targetSnapshot": string, "revisionId": string } ``` |

| 欄位 ||
|---|---|
| `targetSnapshot` | `string` 必填。用於回復的快照。範例： "projects/test-project/global/snapshots/krwlzipynril". |
| `revisionId` | `string` 必填。僅供輸出。修訂版本 ID |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。