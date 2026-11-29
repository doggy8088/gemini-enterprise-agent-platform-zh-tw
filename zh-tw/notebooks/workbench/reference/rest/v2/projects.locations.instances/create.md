---
title: "方法：projects.locations.instances.create"
original_title: "Method: projects.locations.instances.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/create"
lastmod: "2026-10-05T21:20:16+00:00"
---

在指定的專案和位置建立新的 Instance。

### HTTP 請求

`POST https://notebooks.googleapis.com/v2/{parent}/instances`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。格式：`parent=projects/{projectId}/locations/{location}` 針對指定的資源 `parent`，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.create` |

### 查詢參數

| 參數 ||
|---|---|
| `instanceId` | `string` 必填。此執行個體的使用者自訂專屬 ID。 |
| `requestId` | `string` 選填。具冪等性的請求 UUID。 |

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#Instance` 的執行個體。

### 回應主體

若成功，回應主體將包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
