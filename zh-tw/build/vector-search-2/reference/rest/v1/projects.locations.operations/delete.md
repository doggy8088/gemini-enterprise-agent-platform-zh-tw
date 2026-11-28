---
title: "方法：projects.locations.operations.delete"
original_title: "Method: projects.locations.operations.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.operations/delete"
lastmod: "2026-06-09T17:57:15+00:00"
---

# 方法：projects.locations.operations.delete

刪除長時間執行的作業。此方法表示用戶端不再需要該作業的結果，但不會取消該作業。若伺服器不支援此方法，會回傳 `google.rpc.Code.UNIMPLEMENTED`。

### HTTP request

`DELETE https://vectorsearch.googleapis.com/v1/{name}`

### Path parameters

| Parameters ||
|---|---|
| `name` | `string` 要刪除的作業資源名稱。 |

### Request body

請求主體必須為空。

### Response body

若成功，回應主體為空的 JSON 物件。

### Authorization scopes

需要下列 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱 [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM Permissions

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.operations.delete`

詳情請參閱 [IAM documentation](https://cloud.google.com/iam/docs)。
