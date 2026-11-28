---
title: "ListLocationsRequest"
original_title: "ListLocationsRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsRequest"
lastmod: "2026-06-09T17:57:20+00:00"
---

# ListLocationsRequest

`Locations.ListLocations` 的請求訊息。

| JSON representation |
|---|
| ``` { "name": string, "filter": string, "pageSize": integer, "pageToken": string, "extraLocationTypes": [ string ] } ``` |

| Fields ||
|---|---|
| `name` | `string` 擁有 locations 集合的資源（如適用）。 |
| `filter` | `string` 用來將結果縮小至偏好子集的篩選條件。篩選語言接受如 `"displayName=tokyo"` 的字串，詳細說明請見 [AIP-160](https://google.aip.dev/160)。 |
| `pageSize` | `integer` 要傳回的結果數量上限。若未設定，服務會選用預設值。 |
| `pageToken` | `string` 從回應的 `nextPageToken` 欄位收到的分頁 token。傳送該分頁 token 即可取得後續頁面。 |
| `extraLocationTypes[]` | `string` 選用。除非另有明確文件說明，否則請勿使用此欄位。此欄位主要供內部使用。 |
