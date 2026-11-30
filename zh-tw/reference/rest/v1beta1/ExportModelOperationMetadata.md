---
title: "ExportModelOperationMetadata"
original_title: "ExportModelOperationMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExportModelOperationMetadata"
lastmod: "2026-06-09T17:56:32+00:00"
---

# ExportModelOperationMetadata

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/export#google.cloud.aiplatform.v1beta1.ModelService.ExportModel` 作業的詳細資料。
欄位 `genericMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`)`` 作業中繼資料的共通部分。
`outputInfo` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExportModelOperationMetadata#OutputInfo`)`` 僅供輸出。進一步描述此次模型匯出輸出的資訊。

| JSON 表示法 |
|---|
| ``` { "genericMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`) }, "outputInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExportModelOperationMetadata#OutputInfo`) } } ``` |

## OutputInfo

進一步描述 ExportModel 的輸出。補充 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/export#OutputConfig` 的內容。
欄位 `artifactOutputUri` `string` 僅供輸出。如果模型成品正在匯出至 Google Cloud Storage，這就是所建立目錄的完整路徑，模型檔案會寫入該目錄。
`imageOutputUri` `string` 僅供輸出。如果模型映像正在匯出至 Google Artifact Registry，這就是所建立映像的完整路徑。

| JSON 表示法 |
|---|
| ``` { "artifactOutputUri": string, "imageOutputUri": string } ``` |
