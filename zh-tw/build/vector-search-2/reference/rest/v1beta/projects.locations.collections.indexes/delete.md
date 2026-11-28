---
title: "方法：projects.locations.collections.indexes.delete"
original_title: "Method: projects.locations.collections.indexes.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/delete"
lastmod: "2026-06-09T17:56:36+00:00"
---

# 方法：projects.locations.collections.indexes.delete

刪除單一 Index。

### HTTP 請求

`DELETE https://vectorsearch.googleapis.com/v1beta/{name}`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。要刪除的 Index 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/indexes/{index}` |

### 查詢參數

| 參數 ||
|---|---|
| `requestId` | `string` 選填。選填的請求 ID，用於識別請求。請指定不重複的請求 ID，這樣若您必須重試請求，伺服器就能知道：若該請求已完成，應忽略本次請求。伺服器保證自首次請求起至少 60 分鐘內有效。舉例來說，假設您發出初始請求後發生逾時，若您以相同的請求 ID 再次發出請求，伺服器可以檢查是否已收到具有相同請求 ID 的原始作業，若已收到，便會忽略第二次請求。這可避免用戶端意外建立重複的承諾。請求 ID 必須是有效的 UUID，唯一的例外是零 UUID 不受支援（00000000-0000-0000-0000-000000000000）。 |

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.indexes.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
