---
title: "方法：projects.locations.list"
original_title: "Method: projects.locations.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations/list"
lastmod: "2026-06-09T17:56:54+00:00"
---

# 方法：projects.locations.list

列出此服務支援位置的相關資訊。

此方法會根據 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsRequest#FIELDS.name` 欄位中提供的資源範圍列出位置：

- **全域位置**：若 `name` 為空，此方法會列出所有專案皆可使用的公開位置。
- **專案專屬位置**：若 `name` 符合 `projects/{project}` 格式，此方法會列出該特定專案可見的位置，包括已為該專案啟用的公開、私人或其他專案專屬位置。

對於 gRPC 與用戶端程式庫實作，資源名稱會以 `name` 欄位傳入。對於直接服務呼叫，資源名稱會依特定服務實作與版本併入請求路徑。

### HTTP request

`GET https://vectorsearch.googleapis.com/v1/{name}/locations`

### Path parameters

| Parameters ||
|---|---|
| `name` | `string` 擁有位置集合的資源（如適用）。 |

### Query parameters

| Parameters ||
|---|---|
| `filter` | `string` 用於將結果縮小至偏好子集的篩選條件。篩選語言接受 `"displayName=tokyo"` 之類的字串，詳情請參閱 [AIP-160](https://google.aip.dev/160)。 |
| `pageSize` | `integer` 要回傳的結果數量上限。若未設定，服務會選取預設值。 |
| `pageToken` | `string` 從回應中的 `nextPageToken` 欄位收到的頁面 token。傳送該頁面 token 即可取得下一頁。 |
| `extraLocationTypes[]` | `string` 選填。除非另有明確文件說明，否則請勿使用此欄位。此欄位主要供內部使用。 |

### Request body

請求主體必須為空。

### Response body

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsResponse` 的執行個體。

### Authorization scopes

需要下列 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱 [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM Permissions

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.locations.list`

詳情請參閱 [IAM documentation](https://cloud.google.com/iam/docs)。
