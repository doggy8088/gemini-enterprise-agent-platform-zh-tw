---
title: "REST 資源：projects.locations.dataStores.documents"
original_title: "REST Resource: projects.locations.dataStores.documents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores.documents"
lastmod: "2026-10-27T03:41:31+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI 和 ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# REST 資源：projects.locations.dataStores.documents



## Resource: Document

Document 是擷取至 DataStore 的單一內容單位，是 DataStore 的子資源。擷取期間，Document 會被剖析並切分為一或多個 Segment。

| JSON representation |
| --- |
| ``` {   "name": string,   "createTime": string,   "updateTime": string,   "content": {     object (Content)   },   "etag": string,   "metadata": {     object (DocumentMetadata)   } } ``` |

| Fields | |
| --- | --- |
| `name` | `string`  識別碼。Document 的完整資源名稱。  格式：`projects/{project}/locations/{location}/dataStores/{dataStoreId}/documents/{documentId}` documentId 的長度必須為 1 到 63 個字元，且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt)。  當 ImportDocuments 直接匯入檔案（預設來源格式）時，服務會從檔案的 Cloud Storage URI 推導 documentId：重新匯入相同 URI 會更新同一個 Document，而重新命名或移動過的檔案會成為新的 Document。使用 `SOURCE_FORMAT_DOCUMENT_JSON` 時，documentId 取自輸入檔案中給定的 `name`。 |
| `createTime` | `string (Timestamp format)`  僅供輸出。Document 的建立時間戳記。  採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | `string (Timestamp format)`  僅供輸出。Document 上次更新的時間戳記。  採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `content` | `object (Content)`  選填。與此 Document 連結的非結構化資料：即匯入來源的 Cloud Storage 檔案。在 `SOURCE_FORMAT_DOCUMENT_JSON` 輸入檔案的每一行中皆為必填。 |
| `etag` | `string`  選填。Document 的 etag。 |
| `metadata` | `object (DocumentMetadata)`  選填。此 Document 的使用者自訂中繼資料。中繼資料值必須符合父項 DataStore 上定義的 `documentMetadataSchema`。 |

## Content

與此 Document 連結的非結構化資料。

| JSON representation |
| --- |
| ``` {    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "gcsUri": string   // End of mutually exclusive fields. } ``` |

| Fields | |
| --- | --- |
| 非結構化 Document 的內容。以下為互斥欄位清單。回應中最多只會設定其中一個欄位： | |
| `gcsUri` | `string`  內容的 Cloud Storage URI。僅支援 Cloud Storage URI（例如 `gs://bucket-name/path/to/file`）。 |
| 互斥欄位清單結束。 | |

## DocumentMetadata

與 Document 相關聯的使用者自訂中繼資料。

| JSON representation |
| --- |
| ``` {   "value": {     object   } } ``` |

| Fields | |
| --- | --- |
| `value` | `object (Struct format)`  選填。中繼資料值，格式為 JSON 物件。該值必須符合父項 DataStore 上定義的 `documentMetadataSchema`。 |

| Methods | |
| --- | --- |
| `get` | 取得 Document。 |
| `list` | 列出 DataStore 中的 Documents。 |
| `search` | 搜尋單一 DataStore 的 Documents。 |




提供意見回饋
