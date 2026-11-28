---
title: "方法：projects.locations.dataStores.purgeDocuments"
original_title: "Method: projects.locations.dataStores.purgeDocuments"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores/purgeDocuments"
lastmod: "2026-10-27T03:34:37+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# 方法：projects.locations.dataStores.purgeDocuments



啟動長時間執行的作業，從 DataStore 中清除 Document。

`dataStores.purgeDocuments`、`dataStores.importDocuments` 與 `dataStores.patch` 在同一個 DataStore 中一次只能執行一個。當其中一個正在執行時，可以再有一個等候；其後的任何請求都會以 `ABORTED` 失敗，直到執行中的作業完成為止。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{name}:purgeDocuments`

### 路徑參數

| 參數 | |
| --- | --- |
| `name` | `string`  必填。要從中清除 Document 的 DataStore 資源名稱。格式：`projects/{project}/locations/{location}/dataStores/{dataStore}`。 |

### 請求主體

請求主體包含以下結構的資料：

| JSON representation |
| --- |
| ``` {   "purgeOutputConfig": {     object (PurgeOutputConfig)   },   "force": boolean,    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "gcsSource": {     object (GcsSource)   }   // End of mutually exclusive fields. } ``` |

| Fields | |
| --- | --- |
| `purgeOutputConfig` | `object (PurgeOutputConfig)`  選填。清除文件輸出目的地的設定。 |
| `force` | `boolean`  選填。實際執行清除。若 `force` 設為 `false`，會傳回預期的清除數量，不刪除任何 Document。 |
| 要清除的 Document，以其 Document ID 指定。以下為互斥欄位清單。回應中最多只會設定其中一個欄位： | |
| `gcsSource` | `object (GcsSource)`  列出要清除之 Document 的 Cloud Storage 檔案，每行一個 Document ID。每行只包含 ID，而不是完整資源名稱。每個 URI 必須指定單一檔案：不支援模式與資料夾。若某一行不是有效的 Document ID，會回報為錯誤；檔案中若沒有任何有效的 ID，清除作業會失敗。若 ID 指向不存在的 Document，該 ID 會被略過，並計入作業中繼資料中的 `ignoredCount`。每個檔案最多可列出 100,000 個 ID。 |
| 互斥欄位清單結束。 | |

### 回應主體

若成功，回應主體包含 `Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`

詳情請參閱[驗證總覽](/docs/authentication#authorization-gcp)。

## PurgeOutputConfig

清除相關輸出的目的地設定。

| JSON representation |
| --- |
| ``` {   "errorGcsPrefix": string } ``` |

| Fields | |
| --- | --- |
| `errorGcsPrefix` | `string`  選填。清除錯誤的 Cloud Storage 前置字串。該前置字串不得包含任何物件。清除錯誤會寫入此前置字串底下的分片檔案，每行一筆，格式為 JSON 編碼的 `google.rpc.Status` 訊息。 |




提供意見回饋
