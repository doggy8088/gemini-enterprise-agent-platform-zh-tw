---
title: "方法：projects.locations.collections.dataObjects.batchCreate"
original_title: "Method: projects.locations.collections.dataObjects.batchCreate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchCreate"
lastmod: "2026-06-09T17:56:26+00:00"
---

# 方法：projects.locations.collections.dataObjects.batchCreate

批次建立 dataObject。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:batchCreate`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。要在其中建立 DataObject 的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}`。CreateDataObjectRequest 訊息中的 parent 欄位必須與此欄位相符。 |

### 請求主體

請求主體包含具有以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "requests": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchCreate#CreateDataObjectRequest`) } ] } ``` |

| 欄位 ||
|---|---|
| `requests[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchCreate#CreateDataObjectRequest`)`` 必填。指定要建立之資源的請求訊息。單一批次最多可建立 1000 個 DataObject。 |

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchCreate#google.cloud.vectorsearch.v1beta.DataObjectService.BatchCreateDataObjects` 的回應訊息。

若成功，回應主體將包含具有以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "dataObjects": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject`) } ] } ``` |

| 欄位 ||
|---|---|
| `dataObjects[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject`)`` 僅供輸出。已建立的 DataObject。 |

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## CreateDataObjectRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/create#google.cloud.vectorsearch.v1beta.DataObjectService.CreateDataObject` 的請求訊息。

| JSON 表示法 |
|---|
| ``` { "parent": string, "dataObjectId": string, "dataObject": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject`) } } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要在其中建立 DataObject 的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}` |
| `dataObjectId` | `string` 必填。要建立的 dataObject 的 ID。ID 長度必須為 1 到 63 個字元，且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt)。具體而言，長度必須為 1 到 63 個字元，並符合正規表示式 `[a-z](?:[-a-z0-9]{0,61}[a-z0-9])?`。 |
| `dataObject` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject`)`` 必填。要建立的 DataObject。 |
