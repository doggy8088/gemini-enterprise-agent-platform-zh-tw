---
title: "取消操作"
original_title: "cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/cancel"
lastmod: "2026-10-05T21:23:41+00:00"
---

開始對長時間執行的操作進行非同步取消。伺服器會盡力取消操作，但不保證成功。如果伺服器不支援此方法，會回傳 `google.rpc.Code.UNIMPLEMENTED`。用戶端可以使用 `Operations.GetOperation` 或其他方法，檢查取消是否成功，或操作是否在取消後仍已完成。成功取消後，操作不會被刪除，而是變成具有 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation.FIELDS.error` 值、且 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Status.FIELDS.code` 為 `1`（對應 `Code.CANCELLED`）的操作。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{name}:cancel`

### 路徑參數

| Parameters ||
|---|---|
| `name` | `string` 要取消的操作資源名稱。 |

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
