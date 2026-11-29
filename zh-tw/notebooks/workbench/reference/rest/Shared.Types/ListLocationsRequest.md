---
title: "ListLocationsRequest"
original_title: "ListLocationsRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListLocationsRequest"
lastmod: "2026-10-05T21:32:18+00:00"
---

`Locations.ListLocations` 的請求訊息。

| JSON 表示法 |
|---|
| ``` { "name": string, "filter": string, "pageSize": integer, "pageToken": string, "extraLocationTypes": [ string ] } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 擁有位置集合的資源（如果適用）。 |
| `filter` | `string` 用於將結果縮小至偏好子集的篩選條件。篩選語言接受類似 `"displayName=tokyo"` 的字串，詳細說明請參閱 [AIP-160](https://google.aip.dev/160)。 |
| `pageSize` | `integer` 要傳回的結果數量上限。若未設定，服務會選取預設值。 |
| `pageToken` | `string` 從回應中的 `nextPageToken` 欄位收到的頁面 token。傳送該頁面 token 即可接收下一頁。 |
| `extraLocationTypes[]` | `string` 選填。除非另有明確文件說明，否則請勿使用此欄位。這主要是供內部使用。 |