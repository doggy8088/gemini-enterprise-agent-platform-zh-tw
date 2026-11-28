---
title: "GcsSource"
original_title: "GcsSource"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/GcsSource"
lastmod: "2026-11-11T17:59:14+00:00"
---

輸入內容的 Cloud Storage 位置。

| JSON 表示法 |
|---|
| ``` { "inputUris": [ string ], "sourceFormat": enum (`SourceFormat`) } ``` |

| 欄位 ||
|---|---|
| `inputUris[]` | `string` 必填。輸入檔案的 Cloud Storage URI。URI 的讀取方式取決於所用的方法：請參閱 `ImportDocumentsRequest.gcs_source` 與 `PurgeDocumentsRequest.gcs_source`。整個請求（包括每個 URI）不得超過 2,000,000 位元組。URI 集合較大時，請拆分至多個請求。 |
| `sourceFormat` | ``enum (`SourceFormat`)`` 選填。輸入檔案的格式。由 ImportDocuments 使用；PurgeDocuments 會忽略此欄位。 |

## SourceFormat

SourceFormat 指定輸入內容的格式。此列舉可用於 GcsSource 中，通知服務如何解析輸入 URI。

| 列舉 ||
|---|---|
| `SOURCE_FORMAT_UNSPECIFIED` | 預設值。每個輸入 URI 都指向一個要匯入的檔案，或是符合要匯入檔案的模式（請參閱 `ImportDocumentsRequest.gcs_source`）。每個檔案都會匯入為一份獨立的 Document。`UNSTRUCTURED` DataStore 接受 PDF（`.pdf`）、HTML（`.html`）、純文字（`.txt`）、Markdown（`.md`）、JSON（`.json`）、XML（`.xml`）、Word（`.docx`）、PowerPoint（`.pptx`）與 Excel（`.xlsx`、`.xlsm`）檔案，大小上限為 200 MB（200,000,000 位元組）。`VIDEO` DataStore 接受服務可解碼、長度最長 15 小時、大小上限為 600 GB 的影片檔案。不符合這些要求的檔案會列入錯誤報告中，而不會導致匯入失敗。 |
| `SOURCE_FORMAT_DOCUMENT_JSON` | 每個輸入 URI 都指向一個 JSON Lines 檔案：每行一份 Document，採用 Document 資源的 JSON 格式。每行都必須設定 `name`（提供 Document ID）與 `content.gcs_uri`，也可以設定 `metadata`，且必須符合 DataStore 的 `documentMetadataSchema`。輸入 URI 不支援模式。各行所參照的檔案必須符合與 `SOURCE_FORMAT_UNSPECIFIED` 相同的要求。無法解析或不符合規定的行會列入錯誤報告中並略過。 |
