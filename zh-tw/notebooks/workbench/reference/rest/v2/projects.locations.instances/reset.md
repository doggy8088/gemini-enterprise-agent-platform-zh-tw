---
title: "方法：projects.locations.instances.reset"
original_title: "Method: projects.locations.instances.reset"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/reset"
lastmod: "2026-10-05T21:30:53+00:00"
---

重設筆記本執行個體。

### HTTP 請求

`POST https://notebooks.googleapis.com/v2/{name}:reset`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 針對指定的資源 `name`，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.reset` |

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
