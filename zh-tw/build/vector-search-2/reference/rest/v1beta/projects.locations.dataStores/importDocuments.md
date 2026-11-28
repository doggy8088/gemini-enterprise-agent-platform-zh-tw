---
title: "方法：projects.locations.dataStores.importDocuments"
original_title: "Method: projects.locations.dataStores.importDocuments"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores/importDocuments"
lastmod: "2026-10-27T03:41:26+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# 方法：projects.locations.dataStores.importDocuments

啟動一項長時間執行作業，將 Document 匯入 DataStore。

已成功匯入的檔案會被略過，除非其 Cloud Storage 物件自此之後已被覆寫，或者對於 `SOURCE_FORMAT_DOCUMENT_JSON`，其 metadata 已變更。在先前匯入中失敗的檔案會再次處理。無法匯入的個別檔案會記錄在錯誤報告中（請參閱 `ImportOutputConfig.error_gcs_prefix`），而不會導致整個匯入作業失敗。

`dataStores.importDocuments`、`dataStores.purgeDocuments` 與 `dataStores.patch` 在每個 DataStore 上一次只能執行一個。當一個作業執行時，可以再有一個等待；其後的任何請求都會以 `ABORTED` 失敗，直到執行中的作業完成為止。如要匯入大量檔案，請將它們全部列在單一請求的 `inputUris` 中，而不是發送平行請求。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{name}:importDocuments`

### 路徑參數

| 參數 | |
| --- | --- |
| `name` | `string`  必填。要匯入 Document 的 DataStore 資源名稱。格式：`projects/{project}/locations/{location}/dataStores/{dataStore}`。 |

### 請求主體

請求主體包含具有以下結構的資料：

| JSON 表示法 |
| --- |
| ``` {   "importOutputConfig": {     object (ImportOutputConfig)   },    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "gcsSource": {     object (GcsSource)   }   // End of mutually exclusive fields. } ``` |

| 欄位 | |
| --- | --- |
| `importOutputConfig` | `object (ImportOutputConfig)`  選填。匯入文件輸出目的地的設定：寫入匯入錯誤報告的位置。 |
| 必填。輸入內容的來源。以下為互斥欄位清單，回應中最多只會設定其中一個欄位： | |
| `gcsSource` | `object (GcsSource)`  輸入內容的 Cloud Storage 位置。使用預設的 `sourceFormat` 時，URI 可以是如 `gs://my-bucket/folder/*` 的模式，會比對 `folder` 中直接包含的物件，但不包括其子資料夾中的物件。單次匯入最多可包含 100,000 個檔案（`UNSTRUCTURED` DataStore），或 100 個檔案（`VIDEO` DataStore）。 |
| 互斥欄位清單結束。 | |

### 回應主體

若成功，回應主體包含 `Operation` 的執行個體。

### 授權範圍

需要以下其中一個 OAuth 範圍：

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`

詳情請參閱[驗證總覽](/docs/authentication#authorization-gcp)。

## ImportOutputConfig

匯入文件相關輸出目的地的設定。

| JSON 表示法 |
| --- |
| ``` {   "errorGcsPrefix": string } ``` |

| 欄位 | |
| --- | --- |
| `errorGcsPrefix` | `string`  選填。Cloud Storage 位置的 URI 前置字串，用來寫入匯入期間發生的任何錯誤。此前置字串底下不得包含任何物件。錯誤會寫入此前置字串底下的分片檔案中，每行一筆，格式為 JSON 編碼的 `google.rpc.Status` 訊息。若此欄位為空白，則不會寫入錯誤報告。 |
