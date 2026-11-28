---
title: "方法：projects.locations.collections.list"
original_title: "Method: projects.locations.collections.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/list"
lastmod: "2026-06-09T17:56:54+00:00"
---

# 方法：projects.locations.collections.list

列出指定專案與位置中的 Collections。

### HTTP 請求

`GET https://vectorsearch.googleapis.com/v1beta/{parent}/collections`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。ListCollectionsRequest 的父項值 |

### 查詢參數

| 參數 ||
|---|---|
| `pageSize` | `integer` 選填。要求的頁面大小。伺服器回傳的項目數可能少於要求數量。若未指定，伺服器會挑選適當的預設值。 |
| `pageToken` | `string` 選填。識別伺服器應回傳之結果頁面的 token。 |
| `filter` | `string` 選填。篩選結果 |
| `orderBy` | `string` 選填。結果排序方式的提示 |

### 請求主體

請求主體必須為空白。

### 回應主體

回應列出 Collections 的訊息

若成功，回應主體包含下列結構的資料：

| JSON representation |
|---|
| ``` { "collections": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#Collection`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

| Fields ||
|---|---|
| `collections[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#Collection`)`` Collection 清單 |
| `nextPageToken` | `string` 識別伺服器應回傳之結果頁面的 token。 |
| `unreachable[]` | `string` 未排序清單。無法連上的位置。 |

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.collections.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
