---
title: "方法：projects.locations.operations.list"
original_title: "Method: projects.locations.operations.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.operations/list"
lastmod: "2026-06-09T17:56:54+00:00"
---

# 方法：projects.locations.operations.list

列出符合請求中指定篩選條件的作業。若伺服器不支援此方法，會回傳 `UNIMPLEMENTED`。

### HTTP request

`GET https://vectorsearch.googleapis.com/v1/{name}/operations`

### Path parameters

| Parameters ||
|---|---|
| `name` | `string` 作業父項資源的名稱。 |

### Query parameters

| Parameters ||
|---|---|
| `filter` | `string` 標準清單篩選條件。 |
| `pageSize` | `integer` 標準清單頁面大小。 |
| `pageToken` | `string` 標準清單頁面 token。 |
| `returnPartialSuccess` | `boolean` 設為 `true` 時，可連線的作業會照常回傳，無法連線的作業則會在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#FIELDS.unreachable` 欄位中回傳。只有在跨集合讀取時才能設為 `true`。例如，將 `parent` 設為 `"projects/example/locations/-"` 時。此欄位預設不支援，若未在服務或產品專屬文件中明確說明，設定後會導致 `UNIMPLEMENTED` 錯誤。 |

### Request body

請求主體必須為空。

### Response body

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse` 的執行個體。

### Authorization scopes

需要下列 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱 [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM Permissions

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.operations.list`

詳情請參閱 [IAM documentation](https://cloud.google.com/iam/docs)。
