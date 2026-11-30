---
title: "方法：revisions.list"
original_title: "Method: revisions.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions/list"
lastmod: "2026-06-09T17:57:20+00:00"
---

# 方法：revisions.list

**完整名稱**：projects.locations.skills.revisions.list

列出某 Skill 的 Skill 修訂版本。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/revisions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出修訂版本的 Skill 的資源名稱。格式：`projects/{project}/locations/{location}/skills/{skill}`

### 查詢參數

`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。
`filter` `string` 選填。標準清單篩選器。詳情請參閱 [AIP-160](https://google.aip.dev/160)。

支援的欄位（僅限相等比對）：\* `labels`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions/list#google.cloud.aiplatform.v1beta1.SkillRegistryService.ListSkillRevisions` 的回應訊息。

若成功，回應主體包含以下結構的資料：
欄位 `skillRevisions[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions#SkillRevision`)`` 請求頁面中的 Skill 修訂版本清單。
`nextPageToken` `string` 可做為 `pageToken` 傳送以擷取下一頁的 token。若省略此欄位，則沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "skillRevisions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions#SkillRevision`) } ], "nextPageToken": string } ``` |