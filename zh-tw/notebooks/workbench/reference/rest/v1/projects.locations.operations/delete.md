---
title: "刪除操作"
original_title: "delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/delete"
lastmod: "2026-10-05T21:29:55+00:00"
---

刪除長時間執行的操作。此方法表示用戶端不再關心操作結果。此方法不會取消操作。如果伺服器不支援此方法，會回傳 `google.rpc.Code.UNIMPLEMENTED`。

### HTTP 請求

`DELETE https://notebooks.googleapis.com/v1/{name}`

### 路徑參數

| Parameters ||
|---|---|
| `name` | `string` 要刪除的操作資源名稱。 |

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體為空的 JSON 物件。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
