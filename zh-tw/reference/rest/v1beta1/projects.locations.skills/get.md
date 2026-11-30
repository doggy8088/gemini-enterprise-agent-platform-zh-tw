---
title: "方法：skills.get"
original_title: "Method: skills.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/get"
lastmod: "2026-06-09T17:57:15+00:00"
---

# 方法：skills.get

**完整名稱**：projects.locations.skills.get

取得 Skill。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要擷取的 Skill 的資源名稱。格式：`projects/{project}/locations/{location}/skills/{skill}`

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill` 的執行個體。