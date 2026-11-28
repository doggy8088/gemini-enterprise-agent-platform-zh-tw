---
title: "方法：projects.locations.collections.dataObjects.batchUpdate"
original_title: "Method: projects.locations.collections.dataObjects.batchUpdate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchUpdate"
lastmod: "2026-06-09T17:57:11+00:00"
---

# 方法：projects.locations.collections.dataObjects.batchUpdate

批次更新 dataObject。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:batchUpdate`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。要在其中更新 DataObject 的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}`。UpdateDataObjectRequest 訊息中的 parent 欄位必須與此欄位相符。 |

### 請求主體

請求主體包含具有以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "requests": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchUpdate#UpdateDataObjectRequest`) } ] } ``` |

| 欄位 ||
|---|---|
| `requests[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchUpdate#UpdateDataObjectRequest`)`` 必填。指定要更新之資源的請求訊息。單一批次最多可更新 1000 個 DataObject。 |

### 回應主體

若成功，回應主體為空。

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## UpdateDataObjectRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/patch#google.cloud.vectorsearch.v1beta.DataObjectService.UpdateDataObject` 的請求訊息。

| JSON 表示法 |
|---|
| ``` { "dataObject": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject`) }, "updateMask": string } ``` |

| 欄位 ||
|---|---|
| `dataObject` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject`)`` 必填。取代伺服器上資源的 DataObject。 |
| `updateMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。套用至資源的更新遮罩。請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。 |
