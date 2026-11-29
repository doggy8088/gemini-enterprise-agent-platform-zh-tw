---
title: "方法：projects.locations.executions.delete"
original_title: "Method: projects.locations.executions.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/delete"
lastmod: "2026-10-05T21:30:41+00:00"
---

刪除 execution

### HTTP 請求

`DELETE https://notebooks.googleapis.com/v1/{name}`

### 路徑參數

| Parameters ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/executions/{executionId}` 在指定的資源 `name` 上需要具備下列 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.executions.delete` |

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp).