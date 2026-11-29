---
title: "方法：projects.locations.environments.delete"
original_title: "Method: projects.locations.environments.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/delete"
lastmod: "2026-10-05T21:18:05+00:00"
---

刪除單一 Environment。

### HTTP 請求

`DELETE https://notebooks.googleapis.com/v1/{name}`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/environments/{environmentId}` 在指定的資源 `name` 上執行授權時，需要具備以下 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.environments.delete` |

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體會包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
