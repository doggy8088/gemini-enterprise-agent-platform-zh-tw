---
title: "方法：projects.locations.dataStores.documents.get"
original_title: "Method: projects.locations.dataStores.documents.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores.documents/get"
lastmod: "2026-10-27T03:41:28+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI 和 ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# 方法：projects.locations.dataStores.documents.get



取得 Document。

### HTTP 請求

`GET https://vectorsearch.googleapis.com/v1beta/{name}`

### 路徑參數

| Parameters | |
| --- | --- |
| `name` | `string`  必填。Document 資源的名稱。格式：`projects/{project}/locations/{location}/dataStores/{dataStore}/documents/{document}` |

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含一個 `Document` 執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`
* `https://www.googleapis.com/auth/vectorsearch.readonly`

如需更多資訊，請參閱[驗證總覽](/docs/authentication#authorization-gcp)。




提供意見回饋
