---
title: "方法：projects.locations.operations.delete"
original_title: "Method: projects.locations.operations.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/delete"
lastmod: "2026-06-09T17:57:24+00:00"
---

# 方法：projects.locations.operations.delete

刪除長時間執行的作業。此方法表示用戶端已不再關注該作業的結果。此方法不會取消該作業。若伺服器不支援此方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。

### HTTP 請求

`DELETE https://vectorsearch.googleapis.com/v1beta/{name}`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 要刪除的作業資源名稱。 |

### 請求主體

請求主體必須為空白。

### 回應主體

若成功，回應主體為空白的 JSON 物件。

### 授權範圍

需要下列 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱 [驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.operations.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
