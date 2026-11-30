---
title: "方法：skills.retrieve"
original_title: "Method: skills.retrieve"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/retrieve"
lastmod: "2026-06-09T17:56:45+00:00"
---

# 方法：skills.retrieve

**完整名稱**：projects.locations.skills.retrieve

擷取 Skill。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/skills:retrieve`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要擷取 Skill 的位置。格式：`projects/{project}/locations/{location}`

### 查詢參數

`query` `string` 選填。用於尋找相符 Skill 的查詢。
`topK` `integer` 選填。要傳回的 Skill 數量上限。服務傳回的數量可能少於此值。如未指定，最多會傳回 10 個 Skill。最大值為 100。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/retrieve#google.cloud.aiplatform.v1beta1.SkillRegistryService.RetrieveSkills` 的回應訊息。

如果成功，回應主體包含的資料結構如下：
欄位 `retrievedSkills[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/retrieve#RetrievedSkill`)`` 依相似度排序的 Skill（如適用）；否則順序未定義。

| JSON 表示法 |
|---|
| ``` { "retrievedSkills": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/retrieve#RetrievedSkill`) } ] } ``` |

## RetrievedSkill

已擷取的 Skill。
欄位 `skillName` `string` Skill 的資源名稱。格式：projects/{project}/locations/{location}/skills/{skill}
`description` `string` Skill 的說明。

| JSON 表示法 |
|---|
| ``` { "skillName": string, "description": string } ``` |