---
title: "REST 資源：projects.locations"
original_title: "REST Resource: projects.locations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations"
lastmod: "2026-06-09T17:57:15+00:00"
---

# REST 資源：projects.locations

## 資源：Location

代表 Google Cloud 位置的資源。

| JSON representation |
|---|
| ``` { "name": string, "locationId": string, "displayName": string, "labels": { string: string, ... }, "metadata": { "@type": string, field1: ..., ... } } ``` |

| Fields ||
|---|---|
| `name` | `string` 位置的資源名稱，可能因實作而異。例如：`"projects/example-project/locations/us-east1"` |
| `locationId` | `string` 這個位置的標準 ID。例如：`"us-east1"`. |
| `displayName` | `string` 這個位置的易讀名稱，通常是鄰近城市的名稱。例如 "Tokyo"。 |
| `labels` | `map (key: string, value: string)` 位置的跨服務屬性。例如 {"cloud.googleapis.com/region": "us-east1"} 包含 `"key": value` 配對清單的物件。例如：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `metadata` | `object` 服務專屬的中繼資料。例如指定位置的可用容量。包含任意類型欄位的物件。額外欄位 `"@type"` 包含用於識別類型的 URI。例如：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations/get` | 取得位置的相關資訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations/list` | 列出此服務支援的位置相關資訊。 |