---
title: "BatchMigrateResourcesResponse"
original_title: "BatchMigrateResourcesResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchMigrateResourcesResponse"
lastmod: "2026-09-01T18:06:28+00:00"
---

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#google.cloud.aiplatform.v1beta1.MigrationService.BatchMigrateResources` 的回應訊息。
欄位 `migrateResourceResponses[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchMigrateResourcesResponse#MigrateResourceResponse`)`` 成功遷移的資源。

| JSON 表示法 |
|---|
| ``` { "migrateResourceResponses": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchMigrateResourcesResponse#MigrateResourceResponse`) } ] } ``` |

## MigrateResourceResponse

描述已成功遷移的資源。
欄位 `migratableResource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#MigratableResource`)`` 遷移前，位於 ml.googleapis.com、automl.googleapis.com 或 datalabeling.googleapis.com 的識別碼。
`migrated_resource` `Union type` 遷移後，位於 Agent Platform 的資源名稱。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `dataset` `string` 已遷移資料集的資源名稱。
`model` `string` 已遷移模型的資源名稱。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "migratableResource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#MigratableResource`) }, // migrated_resource "dataset": string, "model": string // Union type } ``` |