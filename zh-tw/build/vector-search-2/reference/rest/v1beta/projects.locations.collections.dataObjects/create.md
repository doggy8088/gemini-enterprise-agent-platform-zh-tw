---
title: "方法：projects.locations.collections.dataObjects.create"
original_title: "Method: projects.locations.collections.dataObjects.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/create"
lastmod: "2026-06-09T17:56:58+00:00"
---

# 方法：projects.locations.collections.dataObjects.create

建立 dataObject。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。要在其中建立 DataObject 的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}` |

### 查詢參數

| 參數 ||
|---|---|
| `dataObjectId` | `string` 必填。要建立的 dataObject 的 ID。ID 長度必須為 1 到 63 個字元，且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt)。具體而言，長度必須為 1 到 63 個字元，並符合正規表示式 `[a-z](?:[-a-z0-9]{0,61}[a-z0-9])?`。 |

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject` 的執行個體。

### 回應主體

若成功，回應主體將包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject` 執行個體。

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
