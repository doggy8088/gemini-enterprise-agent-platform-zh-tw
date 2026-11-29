---
title: "方法：projects.locations.operations.cancel"
original_title: "Method: projects.locations.operations.cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations/cancel"
lastmod: "2026-10-05T21:26:26+00:00"
---

對長時間執行的作業啟動非同步取消。伺服器會盡力取消作業，但不保證成功。若伺服器不支援此方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。用戶端可以使用 `Operations.GetOperation` 或其他方法，檢查取消是否成功，或作業是否在取消後仍已完成。成功取消後，作業不會被刪除；而是成為一個作業，其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation.FIELDS.error` 值帶有 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Status.FIELDS.code` 為 `1`，對應 `Code.CANCELLED`。

### HTTP 請求

`POST https://notebooks.googleapis.com/v2/{name}:cancel`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 要取消的作業資源名稱。 |

### 請求主體

請求主體必須為空白。

### 回應主體

若成功，回應主體為空的 JSON 物件。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
