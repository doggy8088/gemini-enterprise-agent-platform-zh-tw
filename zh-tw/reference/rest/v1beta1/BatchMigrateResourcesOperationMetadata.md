---
title: "BatchMigrateResourcesOperationMetadata"
original_title: "BatchMigrateResourcesOperationMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchMigrateResourcesOperationMetadata"
lastmod: "2026-09-01T18:06:28+00:00"
---

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#google.cloud.aiplatform.v1beta1.MigrationService.BatchMigrateResources` 的執行階段作業資訊。
欄位 `genericMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`)`` 作業中繼資料的共通部分。
`partialResults[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchMigrateResourcesOperationMetadata#PartialResult`)`` 反映最新遷移作業進度的部分結果。

| JSON 表示法 |
|---|
| ``` { "genericMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`) }, "partialResults": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchMigrateResourcesOperationMetadata#PartialResult`) } ] } ``` |

## PartialResult

表示批次遷移作業中，針對一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateResourceRequest` 的部分結果。
欄位 `request` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateResourceRequest`)`` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#body.request_body.FIELDS.migrate_resource_requests` 中的值相同。
`result` `Union type` 如果資源的遷移正在進行中，不會設定任何結果。如果資源的遷移已完成，則會填入 error 或其中一個已遷移資源名稱。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 遷移請求失敗時的錯誤結果。
`model` `string` 已遷移的模型資源名稱。
`dataset` `string` 已遷移的資料集資源名稱。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "request": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateResourceRequest`) }, // result "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "model": string, "dataset": string // Union type } ``` |