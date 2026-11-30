---
title: "方法：skills.patch"
original_title: "Method: skills.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/patch"
lastmod: "2026-06-09T17:56:40+00:00"
---

# 方法：skills.patch

**完整名稱**：projects.locations.skills.patch

更新 Skill。

### 端點

patch `https://{service-endpoint}/v1beta1/{skill.name}`   
`PATCH https://{service-endpoint}/v1beta1/{skill.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`skill.name` `string` 識別碼。Skill 的資源名稱。格式：`projects/{project}/locations/{location}/skills/{skill}`

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指定要更新哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill` 的執行個體。

### 回應主體

如果成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。