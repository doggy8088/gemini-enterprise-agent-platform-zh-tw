---
title: "方法：projects.locations.dataStores.documents.list"
original_title: "Method: projects.locations.dataStores.documents.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores.documents/list"
lastmod: "2026-11-11T17:59:17+00:00"
---

列出 DataStore 中的 Documents。

### HTTP 請求

`GET https://vectorsearch.googleapis.com/v1beta/{parent}/documents`

### 路徑參數

| Parameters ||
|---|---|
| `parent` | `string` 必填。要列出 Documents 的 DataStore 資源名稱。格式：`projects/{project}/locations/{location}/dataStores/{dataStore}` |

### 查詢參數

| Parameters ||
|---|---|
| `pageSize` | `integer` 選填。請求的頁面大小。伺服器傳回的項目數可能少於請求數量。若未指定，最多傳回 10 個 Documents。最大值為 1,000；大於此值會強制轉換為 1,000。 |
| `pageToken` | `string` 選填。識別伺服器應傳回的結果頁面的 token。 |

### 請求主體

請求主體必須為空。

### 回應主體

`DocumentService.ListDocuments` 的回應訊息。

若成功，回應主體包含具有下列結構的資料：

| JSON representation |
|---|
| ``` { "documents": [ { object (`Document`) } ], "nextPageToken": string } ``` |

| Fields ||
|---|---|
| `documents[]` | ``object (`Document`)`` Documents 清單。 |
| `nextPageToken` | `string` 識別伺服器應傳回的結果頁面的 token。 |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/vectorsearch`
- `https://www.googleapis.com/auth/vectorsearch.readonly`

如需更多資訊，請參閱 [驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。
