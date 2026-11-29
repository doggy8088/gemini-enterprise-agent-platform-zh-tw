---
title: "方法：projects.locations.instances.delete"
original_title: "Method: projects.locations.instances.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/delete"
lastmod: "2026-10-05T21:31:57+00:00"
---

刪除單一 Instance。

### HTTP 請求

`DELETE https://notebooks.googleapis.com/v2/{name}`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 針對指定的資源 `name`，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.delete` |

### 查詢參數

| 參數 ||
|---|---|
| `requestId` | `string` 選填。具冪等性的請求 UUID。 |

### 請求主體

請求主體必須為空白。

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
