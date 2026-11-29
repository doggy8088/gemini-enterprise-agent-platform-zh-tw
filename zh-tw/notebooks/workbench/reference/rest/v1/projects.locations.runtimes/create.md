---
title: "方法：projects.locations.runtimes.create"
original_title: "Method: projects.locations.runtimes.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/create"
lastmod: "2026-10-05T21:23:17+00:00"
---

在指定的專案與位置中建立新的 Runtime。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{parent}/runtimes`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。格式：`parent=projects/{projectId}/locations/{location}` 在指定資源 `parent` 上進行授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.runtimes.create` |

### 查詢參數

| 參數 ||
|---|---|
| `runtimeId` | `string` 必填。此 Runtime 的使用者自訂專屬 ID。 |
| `requestId` | `string` 冪等請求 UUID。 |

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Runtime` 的執行個體。

### 回應主體

若成功，回應主體將包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
