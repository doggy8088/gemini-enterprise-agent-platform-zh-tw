---
title: "方法：projects.locations.collections.importDataObjects"
original_title: "Method: projects.locations.collections.importDataObjects"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/importDataObjects"
lastmod: "2026-06-09T17:56:17+00:00"
---

# 方法：projects.locations.collections.importDataObjects

啟動長時間執行作業，將 DataObjects 匯入 Collection。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{name}:importDataObjects`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。要匯入 DataObjects 的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}`。 |

### 請求主體

請求主體包含下列結構的資料：

| JSON representation |
|---|
| ``` { // Union field `config` can be only one of the following: "gcsImport": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/importDataObjects#GcsImportConfig`) } // End of list of possible types for union field `config`. } ``` |

| Fields ||
|---|---|
| Union field `config`. The configuration for the import data and error results. `config` can be only one of the following: ||
| `gcsImport` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/importDataObjects#GcsImportConfig`)`` 輸入內容的 Cloud Storage 位置。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.import`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## GcsImportConfig

匯入作業的 Google Cloud Storage 設定。

| JSON representation |
|---|
| ``` { "contentsUri": string, "errorUri": string, "outputUri": string } ``` |

| Fields ||
|---|---|
| `contentsUri` | `string` 必填。要匯入的 Cloud Storage DataObjects 的 URI 前置字串。 |
| `errorUri` | `string` 必填。寫入匯入期間所發生錯誤的 Cloud Storage 位置的 URI 前置字串。 |
| `outputUri` | `string` 選填。寫入成功匯入之 DataObjects 的 DataObject `IDs` 與 `etags` 的 Cloud Storage 位置的 URI 前置字串。服務會將成功匯入的 DataObjects 寫入此前置字串底下的分片檔案。若此欄位為空白，則不會寫入任何輸出。 |
