---
title: "方法：projects.locations.schedules.create"
original_title: "Method: projects.locations.schedules.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/create"
lastmod: "2026-10-05T21:20:23+00:00"
---

在指定的專案與位置中建立新的排程筆記本。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{parent}/schedules`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。格式：`parent=projects/{projectId}/locations/{location}` 在指定的資源 `parent` 上執行授權時，需要具備以下 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.schedules.create` |

### 查詢參數

| 參數 ||
|---|---|
| `scheduleId` | `string` 必填。此排程的使用者自訂專屬 ID。 |

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules#Schedule` 的執行個體。

### 回應主體

如果成功，回應主體會包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
