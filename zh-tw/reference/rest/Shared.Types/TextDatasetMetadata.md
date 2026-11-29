---
title: "TextDatasetMetadata"
original_title: "TextDatasetMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextDatasetMetadata"
lastmod: "2026-06-09T17:56:22+00:00"
---

# TextDatasetMetadata

包含文字 DataItem 的資料集之中繼資料。
欄位 `dataItemSchemaUri` `string` 指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明屬於此資料集的文字 DataItem 的承載資料。
`gcsBucket` `string` 包含此資料集 Blob 資料的 Google Cloud Storage 值區名稱。

| JSON 表示法 |
|---|
| ``` { "dataItemSchemaUri": string, "gcsBucket": string } ``` |