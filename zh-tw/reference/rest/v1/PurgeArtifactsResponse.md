---
title: "PurgeArtifactsResponse"
original_title: "PurgeArtifactsResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PurgeArtifactsResponse"
lastmod: "2026-06-09T17:56:17+00:00"
---

# PurgeArtifactsResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.metadataStores.artifacts/purge#google.cloud.aiplatform.v1.MetadataService.PurgeArtifacts` 的回應訊息。
欄位 `purgeCount` `string (https://developers.google.com/discovery/v1/type-format format)` 此請求刪除的 Artifacts 數量（或者，如果 `force` 為 false，則為即將刪除的 Artifacts 數量）。這個數字可能是估計值。
`purgeSample[]` `string` 即將刪除的 Artifact 名稱範例。只有在 `force` 設為 false 時才會填入。範例數量上限為 100 個（可能傳回較少數量）。

| JSON 表示法 |
|---|
| ``` { "purgeCount": string, "purgeSample": [ string ] } ``` |