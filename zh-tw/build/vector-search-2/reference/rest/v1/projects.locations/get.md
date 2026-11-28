---
title: "方法：projects.locations.get"
original_title: "Method: projects.locations.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations/get"
lastmod: "2026-06-09T17:56:54+00:00"
---

# 方法：projects.locations.get

取得位置的相關資訊。

### HTTP request

`GET https://vectorsearch.googleapis.com/v1/{name}`

### Path parameters

| Parameters ||
|---|---|
| `name` | `string` 位置的資源名稱。 |

### Request body

請求主體必須為空。

### Response body

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsResponse#Location` 的執行個體。

### Authorization scopes

需要下列 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱 [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM Permissions

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.locations.get`

詳情請參閱 [IAM documentation](https://cloud.google.com/iam/docs)。
