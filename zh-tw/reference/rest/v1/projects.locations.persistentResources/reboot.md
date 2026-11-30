---
title: "方法：projects.locations.persistentResources.reboot"
original_title: "Method: projects.locations.persistentResources.reboot"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources/reboot"
lastmod: "2026-06-09T17:57:07+00:00"
---

# 方法：persistentResources.reboot

**完整名稱**：projects.locations.persistentResources.reboot

重新啟動 PersistentResource。

### 端點

post `https://{service-endpoint}/v1/{name}:reboot`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。PersistentResource 資源的名稱。格式：`projects/{project_id_or_number}/locations/{locationId}/persistentResources/{persistentResourceId}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。
