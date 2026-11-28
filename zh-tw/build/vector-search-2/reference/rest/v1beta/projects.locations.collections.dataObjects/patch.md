---
title: "方法：projects.locations.collections.dataObjects.patch"
original_title: "Method: projects.locations.collections.dataObjects.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/patch"
lastmod: "2026-06-09T17:56:36+00:00"
---

# 方法：projects.locations.collections.dataObjects.patch

更新 dataObject。

### HTTP 請求

`PATCH https://vectorsearch.googleapis.com/v1beta/{dataObject.name}`

### 路徑參數

| 參數 ||
|---|---|
| `dataObject.name` | `string` 識別碼。dataObject 的完整資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObjectId}` dataObjectId 長度必須為 1 到 63 個字元，且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt)。 |

### 查詢參數

| 參數 ||
|---|---|
| `updateMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。套用至資源的更新遮罩。請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。 |

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject` 的執行個體。

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject` 的執行個體。

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
