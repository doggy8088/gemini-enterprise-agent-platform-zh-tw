---
title: "方法：projects.locations.servingProfiles.create"
original_title: "Method: projects.locations.servingProfiles.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/create"
lastmod: "2026-09-24T18:15:17+00:00"
---

**完整名稱**：projects.locations.servingProfiles.create

建立 ServingProfile。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/servingProfiles`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 ServingProfile 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`servingProfileId` `string` 必填。要用於 ServingProfile 的 ID，該 ID 將成為 ServingProfile 資源名稱的最後一個組成部分。此值應為 1 至 63 個字元，有效字元為 `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`。

### 要求主體

要求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles#ServingProfile` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。