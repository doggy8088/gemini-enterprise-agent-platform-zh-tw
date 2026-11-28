---
title: "REST 資源：projects.locations"
original_title: "REST Resource: projects.locations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations"
lastmod: "2026-06-09T17:57:34+00:00"
---

# REST 資源：projects.locations

## Resource: Location

表示 Google Cloud 位置的資源。

| JSON representation |
|---|
| ``` { "name": string, "locationId": string, "displayName": string, "labels": { string: string, ... }, "metadata": { "@type": string, field1: ..., ... } } ``` |

| Fields ||
|---|---|
| `name` | `string` 位置的資源名稱，不同實作之間可能有所不同。例如：`"projects/example-project/locations/us-east1"` |
| `locationId` | `string` 此位置的標準 ID。例如：`"us-east1"`。 |
| `displayName` | `string` 此位置的易讀名稱，通常是鄰近城市的名稱。例如「Tokyo」。 |
| `labels` | `map (key: string, value: string)` 位置的跨服務屬性。例如 {"cloud.googleapis.com/region": "us-east1"}。包含一組 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `metadata` | `object` 服務專屬的中繼資料。例如指定位置的可用容量。包含任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations/get` | 取得位置的相關資訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations/list` | 列出此服務支援位置的相關資訊。 |
