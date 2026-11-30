---
title: "PurgeExecutionsResponse"
original_title: "PurgeExecutionsResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PurgeExecutionsResponse"
lastmod: "2026-06-09T17:56:36+00:00"
---

# PurgeExecutionsResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/purge#google.cloud.aiplatform.v1beta1.MetadataService.PurgeExecutions` 的回應訊息。
欄位 `purgeCount` `string (https://developers.google.com/discovery/v1/type-format format)` 此請求已刪除的 Executions 數量（或者，如果 `force` 為 false，則為將刪除的 Executions 數量）。這可能只是估計值。
`purgeSample[]` `string` 將刪除的 Execution 名稱範例。只有在 `force` 設為 false 時才會填入。範例數量上限為 100（可能會傳回較少數量）。

| JSON 表示法 |
|---|
| ``` { "purgeCount": string, "purgeSample": [ string ] } ``` |
