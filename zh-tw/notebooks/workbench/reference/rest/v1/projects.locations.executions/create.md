---
title: "方法：projects.locations.executions.create"
original_title: "Method: projects.locations.executions.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/create"
lastmod: "2026-10-05T21:32:15+00:00"
---

在指定的專案與位置中建立新的 Execution。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{parent}/executions`

### 路徑參數

| Parameters ||
|---|---|
| `parent` | `string` 必填。格式：`parent=projects/{projectId}/locations/{location}` 在指定的資源 `parent` 上需要具備下列 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.executions.create` |

### 查詢參數

| Parameters ||
|---|---|
| `executionId` | `string` 必填。此執行的使用者定義唯一 ID。 |

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions#Execution` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp).