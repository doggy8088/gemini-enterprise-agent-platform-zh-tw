---
title: "方法：publishers.models.get"
original_title: "Method: publishers.models.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/publishers.models/get"
lastmod: "2026-06-09T17:57:11+00:00"
---

# 方法：publishers.models.get

**完整名稱**：publishers.models.get

取得 Model Garden 發布者模型。

### 端點

get `https://{service-endpoint}/v1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。PublisherModel 資源的名稱。格式：`publishers/{publisher}/models/{publisherModel}`

### 查詢參數

`languageCode` `string` 選填。IETF BCP-47 語言代碼，代表應以何種語言撰寫發布者模型的文字資訊。
`view` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/publishers.models/get#PublisherModelView`)`` 選填。PublisherModel 檢視，指定要讀取哪些欄位。
`isHuggingFaceModel` `boolean` 選填。布林值，表示請求的模型是否為 Hugging Face 模型。
`huggingFaceToken` `string` 選填。用於存取 Hugging Face 封閉模型的 token。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/publishers.models#PublisherModel` 的執行個體。

## PublisherModelView

PublisherModel 的檢視列舉。

| Enums ||
|---|---|
| `PUBLISHER_MODEL_VIEW_UNSPECIFIED` | 預設值／未設定值。API 預設使用 BASIC 檢視。 |
| `PUBLISHER_MODEL_VIEW_BASIC` | 包含發布者模型的基本中繼資料，但不包含完整內容。 |
| `PUBLISHER_MODEL_VIEW_FULL` | 包含所有內容。 |
| `PUBLISHER_MODEL_VERSION_VIEW_BASIC` | 包含：VersionId、ModelVersionExternalName 和 SupportedActions。 |
