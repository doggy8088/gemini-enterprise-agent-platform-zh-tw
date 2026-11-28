---
title: "Method: projects.locations.operations.cancel"
original_title: "Method: projects.locations.operations.cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.operations/cancel"
lastmod: "2026-06-09T17:56:50+00:00"
---

# Method: projects.locations.operations.cancel

對長時間執行的作業啟動非同步取消。伺服器會盡力取消作業，但不保證成功。若伺服器不支援此方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。用戶端可以使用 `Operations.GetOperation` 或其他方法，檢查取消是否成功，或作業是否在取消後仍已完成。成功取消後，作業不會被刪除；而是成為一個作業，其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Operation.FIELDS.error` 值帶有 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Status.FIELDS.code` 為 `1`，對應 `Code.CANCELLED`。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1/{name}:cancel`

### 路徑參數

| Parameters ||
|---|---|
| `name` | `string` 要取消的作業資源名稱。 |

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空的 JSON 物件。

### 授權範圍

需要下列 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱 [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.operations.cancel`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
