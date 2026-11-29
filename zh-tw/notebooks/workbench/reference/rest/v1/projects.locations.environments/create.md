---
title: "方法：projects.locations.environments.create"
original_title: "Method: projects.locations.environments.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/create"
lastmod: "2026-10-05T21:29:50+00:00"
---

建立新的 Environment。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{parent}/environments`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。格式：`projects/{projectId}/locations/{location}` 在指定的資源 `parent` 上執行授權時，需要具備以下 [IAM](https://cloud.google.com/iam/docs/) 權限：- `notebooks.environments.create` |

### 查詢參數

| 參數 ||
|---|---|
| `environmentId` | `string` 必填。此環境的使用者自訂專屬 ID。`environmentId` 的長度必須為 1 至 63 個字元，且只能包含小寫字母、數字字元和連字號。第一個字元必須是小寫字母，最後一個字元不能是連字號。 |

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments#Environment` 的執行個體。

### 回應主體

如果成功，回應主體會包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
