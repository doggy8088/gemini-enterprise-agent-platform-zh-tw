---
title: "方法：revisions.get"
original_title: "Method: revisions.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions/get"
lastmod: "2026-06-09T17:56:36+00:00"
---

# 方法：revisions.get

**完整名稱**：projects.locations.skills.revisions.get

取得 Skill 修訂版本。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要擷取的 Skill 修訂版本的資源名稱。格式：`projects/{project}/locations/{location}/skills/{skill}/revisions/{revision}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions#SkillRevision` 的執行個體。