---
title: "方法：projects.locations.servingProfiles.list"
original_title: "Method: projects.locations.servingProfiles.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/list"
lastmod: "2026-09-24T18:15:17+00:00"
---

**完整名稱**：projects.locations.servingProfiles.list

列出 Location 中的 ServingProfiles。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/servingProfiles`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 ServingProfiles 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`pageSize` `integer` 選填。標準清單頁面大小。若未指定，最多會傳回 100 個 ServingProfiles。最大值為 1000；超過 1000 的值會強制調整為 1000。
`pageToken` `string` 選填。標準清單頁面 token。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/list#google.cloud.aiplatform.v1beta1.ServingProfileService.ListServingProfiles` 的回應訊息。

若成功，回應主體包含的資料具有下列結構：
欄位 `servingProfiles[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles#ServingProfile`)`` 僅供輸出。ServingProfiles 的清單。
`nextPageToken` `string` 僅供輸出。用來擷取下一頁結果的 token。

| JSON 表示法 |
|---|
| ``` { "servingProfiles": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles#ServingProfile`) } ], "nextPageToken": string } ``` |