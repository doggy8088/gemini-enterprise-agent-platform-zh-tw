---
title: "方法：projects.locations.operations.get"
original_title: "Method: projects.locations.operations.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.operations/get"
lastmod: "2026-06-09T17:56:45+00:00"
---

# 方法：projects.locations.operations.get

取得長時間執行作業的最新狀態。用戶端可依 API 服務建議的間隔，使用此方法輪詢作業結果。

### HTTP request

`GET https://vectorsearch.googleapis.com/v1/{name}`

### Path parameters

| Parameters ||
|---|---|
| `name` | `string` 作業資源的名稱。 |

### Request body

請求主體必須為空。

### Response body

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### Authorization scopes

需要下列 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱 [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM Permissions

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.operations.get`

詳情請參閱 [IAM documentation](https://cloud.google.com/iam/docs)。
