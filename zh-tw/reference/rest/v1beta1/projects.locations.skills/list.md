---
title: "方法：skills.list"
original_title: "Method: skills.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/list"
lastmod: "2026-06-09T17:57:11+00:00"
---

# 方法：skills.list

**完整名稱**：projects.locations.skills.list

列出 Skill。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/skills`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 Skill 的位置。格式：`projects/{project}/locations/{location}`

### 查詢參數

`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/list#google.cloud.aiplatform.v1beta1.SkillRegistryService.ListSkills` 的回應訊息。

如果成功，回應主體包含的資料結構如下：
欄位 `skills[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill`)`` 這些 Skill。
`nextPageToken` `string` token，可當作 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/list#body.QUERY_PARAMETERS.page_token` 傳送，以擷取下一頁。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "skills": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill`) } ], "nextPageToken": string } ``` |