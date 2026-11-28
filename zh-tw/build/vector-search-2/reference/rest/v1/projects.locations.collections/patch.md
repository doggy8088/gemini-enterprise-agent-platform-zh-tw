---
title: "Method: projects.locations.collections.patch"
original_title: "Method: projects.locations.collections.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections/patch"
lastmod: "2026-06-09T17:56:54+00:00"
---

# Method: projects.locations.collections.patch

更新單一 Collection 的參數。

### HTTP 請求

`PATCH https://vectorsearch.googleapis.com/v1/{collection.name}`

### 路徑參數

| Parameters ||
|---|---|
| `collection.name` | `string` 識別碼。資源名稱 |

### 查詢參數

| Parameters ||
|---|---|
| `updateMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。欄位遮罩用於指定更新時要覆寫 Collection 資源中的哪些欄位。updateMask 中指定的欄位是相對於資源，而非完整請求。若欄位位於遮罩中，就會被覆寫。若使用者未提供遮罩，則請求中出現的所有欄位都會被覆寫。下列欄位支援更新：`displayName`、`description`、`labels`、`dataSchema`、`vectorSchema`。對於 `dataSchema` 與 `vectorSchema`，欄位只能新增、不能刪除，但 `vectorSchema` 中的 `vertexEmbeddingConfig` 可以新增或移除。在 `updateMask` 中使用子欄位路徑也支援 `dataSchema` 與 `vectorSchema` 的部分更新，例如 `dataSchema.properties.foo` 或 `vectorSchema.my_vector_field`。若在 updateMask 中提供 `*`，將執行完整取代。這是以逗號分隔的完整欄位名稱清單。範例：`"user.displayName,photo"`。 |
| `requestId` | `string` 選填。選用的請求 ID，用於識別請求。請指定唯一的請求 ID，以便在必須重試請求時，若請求已完成，伺服器能知道要忽略該請求。伺服器會保證自首次請求起至少 60 分鐘內有效。舉例來說，假設您發出初始請求，而該請求逾時。若您以相同的請求 ID 再次發出請求，伺服器可以檢查是否已收到具有相同請求 ID 的原始作業，若是，則會忽略第二次請求。這可防止用戶端意外建立重複的承諾。請求 ID 必須是有效的 UUID，但不支援全零 UUID（00000000-0000-0000-0000-000000000000）。 |

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections#Collection` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱 [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.collections.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
