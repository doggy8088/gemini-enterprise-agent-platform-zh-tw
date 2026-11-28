---
title: "方法：projects.locations.collections.dataObjects.delete"
original_title: "Method: projects.locations.collections.dataObjects.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/delete"
lastmod: "2026-06-09T17:57:24+00:00"
---

# 方法：projects.locations.collections.dataObjects.delete

刪除 dataObject。

### HTTP 請求

`DELETE https://vectorsearch.googleapis.com/v1beta/{name}`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。要刪除的 DataObject 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObject}` |

### 查詢參數

| 參數 ||
|---|---|
| `etag` | `string` 選填。DataObject 目前的 etag。若提供的 etag 與 DataObject 目前的 etag 不符，刪除作業將遭到阻擋，並傳回 ABORTED 錯誤。 |

### 請求主體

請求主體必須為空白。

### 回應主體

若成功，回應主體為空白的 JSON 物件。

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
