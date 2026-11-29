---
title: "復原執行個體"
original_title: "rollback"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/rollback"
lastmod: "2026-10-05T21:32:20+00:00"
---

將筆記本執行個體復原至先前版本。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{name}:rollback`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `name` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `iam.permissions.none` |

### 請求主體

請求主體包含下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "targetSnapshot": string } ``` |

| 欄位 ||
|---|---|
| `targetSnapshot` | `string` 必填。用於復原的快照。範例：`projects/test-project/global/snapshots/krwlzipynril`。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
