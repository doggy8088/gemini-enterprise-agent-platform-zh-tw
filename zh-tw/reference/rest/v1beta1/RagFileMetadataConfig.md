---
title: "RagFileMetadataConfig"
original_title: "RagFileMetadataConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileMetadataConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

RagFile 的中繼資料設定。
欄位 `metadata_schema_source` `Union type` 指定中繼資料結構描述來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `gcsMetadataSchemaSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`)`` Google Cloud Storage 位置。支援匯入個別檔案以及整個 Google Cloud Storage 目錄。範例格式： - `gs://bucketName/my_directory/objectName/metadataSchema.json` - `gs://bucketName/my_directory` 如果使用者提供目錄，中繼資料結構描述將從該目錄中以 "metadataSchema.json" 結尾的檔案讀取。
`googleDriveMetadataSchemaSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#GoogleDriveSource`)`` Google Drive 位置。支援匯入個別檔案以及 Google Drive 資料夾。如果使用者提供資料夾，中繼資料結構描述將從該目錄中以 "metadataSchema.json" 結尾的檔案讀取。
`inlineMetadataSchemaSource` `string` 內嵌中繼資料結構描述來源。必須是 JSON 字串。
互斥欄位清單結束。 `metadata_source` `Union type` 指定中繼資料來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `gcsMetadataSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`)`` Google Cloud Storage 位置。支援匯入個別檔案以及整個 Google Cloud Storage 目錄。範例格式： - `gs://bucketName/my_directory/objectName/metadata.json` - `gs://bucketName/my_directory` 如果使用者提供目錄，中繼資料將從該目錄中以 "metadata.json" 結尾的檔案讀取。
`googleDriveMetadataSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#GoogleDriveSource`)`` Google Drive 位置。支援匯入個別檔案以及 Google Drive 資料夾。如果使用者提供目錄，中繼資料將從該目錄中以 "metadata.json" 結尾的檔案讀取。
`inlineMetadataSource` `string` 內嵌中繼資料來源。必須是 JSON 字串。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // metadata_schema_source "gcsMetadataSchemaSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`) }, "googleDriveMetadataSchemaSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#GoogleDriveSource`) }, "inlineMetadataSchemaSource": string // Union type // metadata_source "gcsMetadataSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`) }, "googleDriveMetadataSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#GoogleDriveSource`) }, "inlineMetadataSource": string // Union type } ``` |
