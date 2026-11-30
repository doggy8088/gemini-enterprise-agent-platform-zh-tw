---
title: "方法：projects.locations.metadataStores.contexts.patch"
original_title: "Method: projects.locations.metadataStores.contexts.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/patch"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.metadataStores.contexts.patch

更新已儲存的 Context。

### 端點

patch `https://{service-endpoint}/v1beta1/{context.name}`   
`PATCH https://{service-endpoint}/v1beta1/{context.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`context.name` `string` 不可變更。Context 的資源名稱。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指出應更新哪些欄位的 FieldMask。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。
`allowMissing` `boolean` 若設為 true，且找不到 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts#Context`，系統會建立新的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts#Context`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts#Context` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts#Context` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.contexts.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
