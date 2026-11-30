---
title: "方法：projects.locations.persistentResources.patch"
original_title: "Method: projects.locations.persistentResources.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources/patch"
lastmod: "2026-06-09T17:56:36+00:00"
---

# 方法：persistentResources.patch

**完整名稱**：projects.locations.persistentResources.patch

更新 PersistentResource。

### 端點

patch `https://{service-endpoint}/v1/{persistentResource.name}`   
`PATCH https://{service-endpoint}/v1/{persistentResource.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`persistentResource.name` `string` 不可變更。PersistentResource 的資源名稱。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。指定更新方法要在 PersistentResource 中覆寫的欄位。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources#PersistentResource` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。
