---
title: "ImageDatasetMetadata"
original_title: "ImageDatasetMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ImageDatasetMetadata"
lastmod: "2026-06-09T17:56:58+00:00"
---

# ImageDatasetMetadata

包含圖片 DataItem 的資料集之中繼資料。
欄位 `dataItemSchemaUri` `string` 指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明屬於此資料集的圖片 DataItem 的承載資料。
`gcsBucket` `string` 包含此資料集 Blob 資料的 Google Cloud Storage 值區名稱。

| JSON 表示法 |
|---|
| ``` { "dataItemSchemaUri": string, "gcsBucket": string } ``` |