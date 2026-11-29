---
title: "方法：projects.locations.schedules.delete"
original_title: "Method: projects.locations.schedules.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/delete"
lastmod: "2026-10-05T21:30:42+00:00"
---

刪除排程及其所有底層工作

### HTTP 請求

`DELETE https://notebooks.googleapis.com/v1/{name}`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/schedules/{scheduleId}` 在指定的資源 `name` 上執行授權時，需要具備以下 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.schedules.delete` |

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
