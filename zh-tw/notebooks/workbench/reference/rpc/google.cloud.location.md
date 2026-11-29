---
title: "google.cloud.location"
original_title: "google.cloud.location"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location"
lastmod: "2026-10-05T21:30:19+00:00"
---

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Locations` （介面）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.GetLocationRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.ListLocationsRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.ListLocationsResponse` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Location` （訊息）

## Locations

提供服務相關位置資訊的抽象介面。服務專屬中繼資料是透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Location.FIELDS.google.protobuf.Any.google.cloud.location.Location.metadata` 欄位提供。

| GetLocation |
|---|
| `` rpc GetLocation(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.GetLocationRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Location`) `` 取得位置的相關資訊。 授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - ` https://www.googleapis.com/auth/notebooks` 詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

| ListLocations |
|---|
| `` rpc ListLocations(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.ListLocationsRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.ListLocationsResponse`) `` 列出此服務支援的位置相關資訊。這個方法會根據 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.ListLocationsRequest.FIELDS.string.google.cloud.location.ListLocationsRequest.name` 欄位中提供的資源範圍，列出位置：- **全域位置**：如果 `name` 為空，這個方法會列出所有專案都可用的公開位置。- **專案專屬位置**：如果 `name` 遵循 `projects/{project}` 格式，這個方法會列出該特定專案可見的位置。包括為該專案啟用的公開、私人或其他專案專屬位置。對於 gRPC 與用戶端程式庫實作，資源名稱會以 `name` 欄位傳遞。對於直接服務呼叫，資源名稱會根據特定服務實作與版本，併入請求路徑。 授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - ` https://www.googleapis.com/auth/notebooks` 詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

## GetLocationRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Locations.GetLocation` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 位置的資源名稱。 |

## ListLocationsRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Locations.ListLocations` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 擁有位置集合的資源（如適用）。 |
| `filter` | `string` 用於將結果縮小至偏好子集的篩選器。篩選語言接受 `"displayName=tokyo"` 這類字串，詳細說明請參閱 [AIP-160](https://google.aip.dev/160)。 |
| `page_size` | `int32` 要傳回的結果數量上限。如果未設定，服務會選擇預設值。 |
| `page_token` | `string` 從回應中的 `next_page_token` 欄位收到的分頁 token。請傳送該分頁 token 以接收下一頁。 |
| `extra_location_types[]` | `string` 選填。除非文件另有明確說明，否則請勿使用這個欄位。這主要是供內部使用。 |

## ListLocationsResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Locations.ListLocations` 的回應訊息。

| Fields ||
|---|---|
| `locations[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Location` 符合請求中指定篩選器的位置清單。 |
| `next_page_token` | `string` 標準 List 下一頁 token。 |

## Location

代表 Google Cloud 位置的資源。

| Fields ||
|---|---|
| `name` | `string` 位置的資源名稱，視實作而定可能有所不同。例如：`"projects/example-project/locations/us-east1"` |
| `location_id` | `string` 這個位置的正式 ID。例如：`"us-east1"`。 |
| `display_name` | `string` 這個位置的友善名稱，通常是鄰近城市名稱。例如 "Tokyo"。 |
| `labels` | `map<string, string>` 位置的跨服務屬性。例如 {"cloud.googleapis.com/region": "us-east1"} |
| `metadata` | `https://protobuf.dev/reference/protobuf/google.protobuf#any` 服務專屬中繼資料。例如指定位置的可用容量。 |