---
title: "VideoDatasetMetadata"
original_title: "VideoDatasetMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoDatasetMetadata"
lastmod: "2026-06-09T17:57:07+00:00"
---

# VideoDatasetMetadata

包含 Video DataItems 的資料集之中繼資料。
欄位 `dataItemSchemaUri` `string` 指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明屬於此資料集的 Video DataItems 的承載資料。
`gcsBucket` `string` 包含此資料集 Blob 資料的 Google Cloud Storage 值區名稱。

| JSON 表示法 |
|---|
| ``` { "dataItemSchemaUri": string, "gcsBucket": string } ``` |