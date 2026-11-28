---
title: "方法：projects.locations.operations.list"
original_title: "Method: projects.locations.operations.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/list"
lastmod: "2026-06-09T17:56:58+00:00"
---

# Method: projects.locations.operations.list

列出符合請求中指定篩選條件的操作。如果伺服器不支援這個方法，會傳回 `UNIMPLEMENTED`。

### HTTP request

`GET https://vectorsearch.googleapis.com/v1beta/{name}/operations`

### Path parameters

| Parameters ||
|---|---|
| `name` | `string` 操作父項資源的名稱。 |

### Query parameters

| Parameters ||
|---|---|
| `filter` | `string` 標準清單篩選條件。 |
| `pageSize` | `integer` 標準清單頁面大小。 |
| `pageToken` | `string` 標準清單頁面 token。 |
| `returnPartialSuccess` | `boolean` 設為 `true` 時，可連線的操作會照常傳回，無法連線的操作則會傳回於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#FIELDS.unreachable` 欄位。只有在跨集合讀取時才能設為 `true`。例如 `parent` 設為 `"projects/example/locations/-"` 時。這個欄位預設不受支援，設定後會產生 `UNIMPLEMENTED` 錯誤，除非特定服務或產品文件另有明確說明。 |

### Request body

請求主體必須為空。

### Response body

如果成功，回應主體會包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse` 的執行個體。

### Authorization scopes

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

如需更多資訊，請參閱 [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM Permissions

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.operations.list`

如需更多資訊，請參閱 [IAM documentation](https://cloud.google.com/iam/docs)。
