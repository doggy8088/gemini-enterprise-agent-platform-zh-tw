---
title: "ExportDataOperationMetadata"
original_title: "ExportDataOperationMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExportDataOperationMetadata"
lastmod: "2026-06-09T17:56:54+00:00"
---

# ExportDataOperationMetadata

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/export#google.cloud.aiplatform.v1beta1.DatasetService.ExportData` 的執行階段作業資訊。
欄位 `genericMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`)`` 作業中繼資料的共通部分。
`gcsOutputDirectory` `string` Google Cloud Storage 目錄，其路徑以 '/' 結尾。匯出的資料會儲存在該目錄中。

| JSON 表示法 |
|---|
| ``` { "genericMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`) }, "gcsOutputDirectory": string } ``` |
