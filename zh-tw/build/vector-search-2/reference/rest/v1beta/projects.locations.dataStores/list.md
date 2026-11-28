---
title: "方法：projects.locations.dataStores.list"
original_title: "Method: projects.locations.dataStores.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores/list"
lastmod: "2026-10-27T03:41:22+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# 方法：projects.locations.dataStores.list

列出指定專案與位置中的 DataStore。

### HTTP 請求

`GET https://vectorsearch.googleapis.com/v1beta/{parent}/dataStores`

### 路徑參數

| 參數 | |
| --- | --- |
| `parent` | `string`  必填。ListDataStoresRequest 的父項值。 |

### 查詢參數

| 參數 | |
| --- | --- |
| `pageSize` | `integer`  選填。要求的頁面大小。伺服器傳回的項目數量可能少於要求數量。若未指定，伺服器會選取適當的預設值。 |
| `pageToken` | `string`  選填。識別伺服器應傳回的結果頁面的 token。 |
| `filter` | `string`  選填。篩選結果 |
| `orderBy` | `string`  選填。結果排序方式的提示 |

### 請求主體

請求主體必須為空白。

### 回應主體

列出 DataStore 的回應訊息。

若成功，回應主體包含具有以下結構的資料：

| JSON 表示法 |
| --- |
| ``` {   "dataStores": [     {       object (DataStore)     }   ],   "nextPageToken": string,   "unreachable": [     string   ] } ``` |

| 欄位 | |
| --- | --- |
| `dataStores[]` | `object (DataStore)`  DataStore 清單 |
| `nextPageToken` | `string`  識別伺服器應傳回的結果頁面的 token。 |
| `unreachable[]` | `string`  未排序清單。無法連線的位置。 |

### 授權範圍

需要以下其中一個 OAuth 範圍：

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`
* `https://www.googleapis.com/auth/vectorsearch.readonly`

詳情請參閱[驗證總覽](/docs/authentication#authorization-gcp)。
