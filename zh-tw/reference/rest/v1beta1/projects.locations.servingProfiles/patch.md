---
title: "方法：projects.locations.servingProfiles.patch"
original_title: "Method: projects.locations.servingProfiles.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/patch"
lastmod: "2026-09-24T18:15:17+00:00"
---

**完整名稱**：projects.locations.servingProfiles.patch

更新 ServingProfile。

### 端點

patch `https://{service-endpoint}/v1beta1/{servingProfile.name}`   
`PATCH https://{service-endpoint}/v1beta1/{servingProfile.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`servingProfile.name` `string` 識別碼。ServingProfile 的資源名稱。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。要更新的欄位清單；請參閱 <https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask>。若省略，則會更新所有已填入（非空白）的可變欄位；若設為 `["*"]`，則會完整取代所有可變欄位（未填入的值會被清除）。

這是以完整欄位名稱組成的逗號分隔清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles#ServingProfile` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles#ServingProfile` 的執行個體。