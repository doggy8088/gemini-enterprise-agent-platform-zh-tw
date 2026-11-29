---
title: "方法：projects.locations.list"
original_title: "Method: projects.locations.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations/list"
lastmod: "2026-10-05T21:26:48+00:00"
---

列出此服務支援的位置相關資訊。

這個方法會根據 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListLocationsRequest#FIELDS.name` 欄位提供的資源範圍列出位置：

- **全域位置**：如果 `name` 為空，這個方法會列出所有專案皆可使用的公開位置。
- **專案專屬位置**：如果 `name` 採用 `projects/{project}` 格式，這個方法會列出該特定專案可見的位置，包括已為該專案啟用的公開、私人或其他專案專屬位置。

對於 gRPC 與用戶端程式庫實作，資源名稱會以 `name` 欄位傳遞。對於直接服務呼叫，資源名稱會根據特定服務實作與版本併入請求路徑。

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{name}/locations`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 擁有位置集合的資源（如適用）。 |

### 查詢參數

| 參數 ||
|---|---|
| `filter` | `string` 用來將結果縮小為偏好子集的篩選條件。篩選語言可接受 `"displayName=tokyo"` 這類字串，詳細說明請參閱 [AIP-160](https://google.aip.dev/160)。 |
| `pageSize` | `integer` 要傳回的結果數量上限。如未設定，服務會選取預設值。 |
| `pageToken` | `string` 從回應中的 `nextPageToken` 欄位收到的分頁 token。傳送該分頁 token 即可收到下一頁。 |
| `extraLocationTypes[]` | `string` 選用。除非文件另有明確說明，否則請勿使用這個欄位。這主要供內部使用。 |

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體會包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListLocationsResponse` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。