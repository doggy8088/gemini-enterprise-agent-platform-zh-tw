---
title: "建立執行個體"
original_title: "create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/create"
lastmod: "2026-10-05T21:17:26+00:00"
---

在指定專案與位置中建立新的執行個體。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{parent}/instances`

### 路徑參數

| Parameters ||
|---|---|
| `parent` | `string` 必要。格式：`parent=projects/{projectId}/locations/{location}` 在指定的資源 `parent` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.instances.create` |

### 查詢參數

| Parameters ||
|---|---|
| `instanceId` | `string` 必要。此執行個體的使用者自訂專屬 ID。 |

### 請求主體

請求主體包含一個執行個體，屬於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#Instance`.

### 回應主體

如果成功，回應主體包含新建立的執行個體，屬於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation`.

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。