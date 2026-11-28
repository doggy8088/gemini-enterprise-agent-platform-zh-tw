---
title: "方法：projects.locations.collections.dataObjects.batchDelete"
original_title: "Method: projects.locations.collections.dataObjects.batchDelete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchDelete"
lastmod: "2026-06-09T17:56:40+00:00"
---

# 方法：projects.locations.collections.dataObjects.batchDelete

批次刪除 dataObject。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:batchDelete`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。要在其中刪除 DataObject 的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}`。 |

### 請求主體

請求主體包含具有以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "requests": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchDelete#DeleteDataObjectRequest`) } ] } ``` |

| 欄位 ||
|---|---|
| `requests[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchDelete#DeleteDataObjectRequest`)`` 必填。指定要刪除之資源的請求訊息。單一批次最多可刪除 1000 個 DataObject。 |

### 回應主體

若成功，回應主體為空的 JSON 物件。

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## DeleteDataObjectRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/delete#google.cloud.vectorsearch.v1beta.DataObjectService.DeleteDataObject` 的請求訊息。

| JSON 表示法 |
|---|
| ``` { "name": string, "etag": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。要刪除的 DataObject 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObject}` |
| `etag` | `string` 選填。DataObject 目前的 etag。若提供的 etag 與 DataObject 目前的 etag 不符，刪除作業將被封鎖，並傳回 ABORTED 錯誤。 |
