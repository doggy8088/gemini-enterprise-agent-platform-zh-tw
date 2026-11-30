---
title: "方法：skills.create"
original_title: "Method: skills.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/create"
lastmod: "2026-06-09T17:57:34+00:00"
---

# 方法：skills.create

**完整名稱**：projects.locations.skills.create

建立 Skill。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/skills`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 Skill 的位置。格式：`projects/{project}/locations/{location}`

### 查詢參數

`skillId` `string` 必填。要用於 Skill 的 ID，此 ID 將成為 Skill 資源名稱的最後一個組成部分。

若未提供，系統會產生一個 ID。

此值必須為 1 至 63 個字元。有效字元為小寫字母、數字和連字號。第一個字元必須是小寫字母，最後一個字元必須是小寫字母或數字。具體而言，此 ID 必須符合規則運算式：`^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`。詳情請參閱 [AIP-122](https://aip.dev/122#resource-id-segments)。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill` 的執行個體。

### 回應主體

如果成功，回應主體會包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。