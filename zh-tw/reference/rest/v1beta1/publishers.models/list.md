---
title: "方法：models.list"
original_title: "Method: models.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models/list"
lastmod: "2026-06-09T17:56:32+00:00"
---

# 方法：models.list

**完整名稱**：publishers.models.list

列出 Model Garden 中的發布者模型。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/models`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要列出 PublisherModels 的 Publisher 名稱。格式：`publishers/{publisher}`

### 查詢參數

`filter` `string` 選填。 標準清單篩選條件。
`pageSize` `integer` 選填。 標準清單頁面大小。
`pageToken` `string` 選填。 標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models/list#google.cloud.aiplatform.v1beta1.ModelGardenService.ListPublisherModels` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models/list#body.ListPublisherModelsResponse.FIELDS.next_page_token` 取得。
`view` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PublisherModelView`)`` 選填。 PublisherModel 檢視，指定要讀取哪些欄位。
`orderBy` `string` 選填。 以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。
`languageCode` `string` 選填。 IETF BCP-47 語言代碼，代表應以何種語言撰寫發布者模型的文字資訊。若未設定，預設為英文 (en)。
`listAllVersions` `boolean` 選填。 若將此旗標設為 true，列出所有發布者模型版本。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models/list#google.cloud.aiplatform.v1beta1.ModelGardenService.ListPublisherModels` 的回應訊息。

若成功，回應主體包含具有以下結構的資料：
欄位 `publisherModels[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#PublisherModel`)`` 請求頁面中的 PublisherModels 清單。
`nextPageToken` `string` 用於擷取下一頁結果的 token。請傳遞至 \[models.list.page_token\]\[\] 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "publisherModels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#PublisherModel`) } ], "nextPageToken": string } ``` |