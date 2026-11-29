---
title: "刪除執行個體"
original_title: "delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/delete"
lastmod: "2026-10-05T21:23:04+00:00"
---

刪除單一執行個體。

### HTTP 請求

`DELETE https://notebooks.googleapis.com/v1/{name}`

### 路徑參數

| Parameters ||
|---|---|
| `name` | `string` 必要。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `name` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.instances.delete` |

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體包含一個執行個體，屬於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation`.

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。