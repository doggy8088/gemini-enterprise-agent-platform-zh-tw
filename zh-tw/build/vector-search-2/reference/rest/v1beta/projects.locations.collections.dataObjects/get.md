---
title: "方法：projects.locations.collections.dataObjects.get"
original_title: "Method: projects.locations.collections.dataObjects.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/get"
lastmod: "2026-06-09T17:56:17+00:00"
---

# 方法：projects.locations.collections.dataObjects.get

取得資料物件。

### HTTP 請求

`GET https://vectorsearch.googleapis.com/v1beta/{name}`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。DataObject 資源的名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObject}` |

### 請求主體

請求主體必須為空白。

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject` 的執行個體。

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
