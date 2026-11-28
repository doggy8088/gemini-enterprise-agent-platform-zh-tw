---
title: "方法：projects.locations.collections.indexes.list"
original_title: "Method: projects.locations.collections.indexes.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/list"
lastmod: "2026-06-09T17:56:58+00:00"
---

# 方法：projects.locations.collections.indexes.list

列出指定專案和位置中的 Indexes。

### HTTP 請求

`GET https://vectorsearch.googleapis.com/v1beta/{parent}/indexes`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。ListIndexesRequest 的父項值 |

### 查詢參數

| 參數 ||
|---|---|
| `pageSize` | `integer` 選填。請求的頁面大小。伺服器傳回的項目數量可能少於請求數量。若未指定，伺服器會選取適當的預設值。 |
| `pageToken` | `string` 選填。識別伺服器應傳回之結果頁面的 token。 |
| `filter` | `string` 選填。篩選結果 |
| `orderBy` | `string` 選填。結果排序方式的提示 |

### 請求主體

請求主體必須為空。

### 回應主體

用於回應列出 Indexes 的訊息

若成功，回應主體包含下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "indexes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#Index`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `indexes[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#Index`)`` Index 清單 |
| `nextPageToken` | `string` 識別伺服器應傳回之結果頁面的 token。 |

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.indexes.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
