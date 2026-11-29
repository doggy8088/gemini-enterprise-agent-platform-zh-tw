---
title: "取得操作"
original_title: "get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/get"
lastmod: "2026-10-05T21:30:59+00:00"
---

取得長時間執行操作的最新狀態。用戶端可以使用此方法，依 API 服務建議的間隔輪詢操作結果。

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{name}`

### 路徑參數

| Parameters ||
|---|---|
| `name` | `string` 操作資源的名稱。 |

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體包含一個執行個體，屬於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation`.

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
