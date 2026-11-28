---
title: "方法：projects.locations.operations.get"
original_title: "Method: projects.locations.operations.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/get"
lastmod: "2026-06-09T17:57:29+00:00"
---

# 方法：projects.locations.operations.get

取得長時間執行作業的最新狀態。用戶端可依 API 服務建議的間隔，使用此方法輪詢作業結果。

### HTTP 請求

`GET https://vectorsearch.googleapis.com/v1beta/{name}`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 作業資源的名稱。 |

### 請求主體

請求主體必須為空白。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱 [驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.operations.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
