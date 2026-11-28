---
title: "方法：projects.locations.dataStores.get"
original_title: "Method: projects.locations.dataStores.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores/get"
lastmod: "2026-10-27T03:41:33+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# 方法：projects.locations.dataStores.get

取得單一 DataStore 的詳細資料。

### HTTP 請求

`GET https://vectorsearch.googleapis.com/v1beta/{name}`

### 路徑參數

| 參數 | |
| --- | --- |
| `name` | `string`  必填。資源的名稱 |

### 請求主體

請求主體必須為空白。

### 回應主體

若成功，回應主體包含 `DataStore` 的執行個體。

### 授權範圍

需要以下其中一個 OAuth 範圍：

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`
* `https://www.googleapis.com/auth/vectorsearch.readonly`

詳情請參閱[驗證總覽](/docs/authentication#authorization-gcp)。
