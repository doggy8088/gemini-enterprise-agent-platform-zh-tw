---
title: "ListLocationsResponse"
original_title: "ListLocationsResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsResponse"
lastmod: "2026-06-09T17:57:11+00:00"
---

# ListLocationsResponse

`Locations.ListLocations` 的回應訊息。

| JSON representation |
|---|
| ``` { "locations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsResponse#Location`) } ], "nextPageToken": string } ``` |

| Fields ||
|---|---|
| `locations[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsResponse#Location`)`` 符合請求中指定篩選條件的位置清單。 |
| `nextPageToken` | `string` 標準的 List 下一頁 token。 |

## Location

代表 Google Cloud 位置的資源。

| JSON representation |
|---|
| ``` { "name": string, "locationId": string, "displayName": string, "labels": { string: string, ... }, "metadata": { "@type": string, field1: ..., ... } } ``` |

| Fields ||
|---|---|
| `name` | `string` 位置的資源名稱，不同實作之間可能有所差異。例如：`"projects/example-project/locations/us-east1"` |
| `locationId` | `string` 此位置的標準 ID。例如：`"us-east1"`。 |
| `displayName` | `string` 此位置的易讀名稱，通常是鄰近城市的名稱。例如 "Tokyo"。 |
| `labels` | `map (key: string, value: string)` 位置的跨服務屬性。例如 {"cloud.googleapis.com/region": "us-east1"} 一個包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `metadata` | `object` 服務專屬的中繼資料。例如指定位置的可用容量。一個包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用來識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
