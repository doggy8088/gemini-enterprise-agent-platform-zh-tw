---
title: "方法：projects.locations.list"
original_title: "Method: projects.locations.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations/list"
lastmod: "2026-06-09T17:56:17+00:00"
---

# Method: projects.locations.list

列出這項服務支援的位置相關資訊。

這個方法會根據 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsRequest#FIELDS.name` 欄位提供的資源範圍列出位置：

- **全域位置**：如果 `name` 為空，這個方法會列出所有專案都能使用的公開位置。
- **專案專屬位置**：如果 `name` 符合 `projects/{project}` 格式，這個方法會列出該專案可見的位置，包括已為該專案啟用的公開、私人或其他專案專屬位置。

對於 gRPC 和用戶端程式庫的實作，資源名稱會以 `name` 欄位傳入。對於直接呼叫服務的情況，資源名稱會根據特定服務實作與版本，併入請求路徑中。

### HTTP request

`GET https://vectorsearch.googleapis.com/v1beta/{name}/locations`

### Path parameters

| Parameters ||
|---|---|
| `name` | `string` 擁有位置集合的資源（如適用）。 |

### Query parameters

| Parameters ||
|---|---|
| `filter` | `string` 用來將結果縮小至偏好子集的篩選條件。篩選語言接受 `"displayName=tokyo"` 這類字串，詳細說明請參閱 [AIP-160](https://google.aip.dev/160)。 |
| `pageSize` | `integer` 要傳回的結果數量上限。如果未設定，服務會選用預設值。 |
| `pageToken` | `string` 從回應的 `nextPageToken` 欄位取得的頁面 token。傳送該頁面 token 即可取得下一頁。 |
| `extraLocationTypes[]` | `string` 選用。除非另有明確文件說明，否則請勿使用這個欄位。主要供內部使用。 |

### Request body

請求主體必須為空。

### Response body

如果成功，回應主體會包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsResponse` 的執行個體。

### Authorization scopes

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

如需更多資訊，請參閱 [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM Permissions

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.locations.list`

如需更多資訊，請參閱 [IAM documentation](https://cloud.google.com/iam/docs)。
