---
title: "方法：projects.locations.runtimes.get"
original_title: "Method: projects.locations.runtimes.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/get"
lastmod: "2026-10-05T21:32:01+00:00"
---

取得單一 Runtime 的詳細資料。位置必須是區域端點，而非可用區端點。

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{name}`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/runtimes/{runtimeId}` 在指定資源 `name` 上進行授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.runtimes.get` |

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Runtime` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
