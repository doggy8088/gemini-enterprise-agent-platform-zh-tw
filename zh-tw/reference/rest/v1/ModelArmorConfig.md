---
title: "ModelArmorConfig"
original_title: "ModelArmorConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelArmorConfig"
lastmod: "2026-06-09T17:56:36+00:00"
---

# ModelArmorConfig

Model Armor 的設定。

Model Armor 是 Google Cloud 服務，可為提示詞與回應提供安全與防護篩選，協助保護您的 AI 應用程式免於有害內容、敏感資料外洩與提示詞注入攻擊等風險。
欄位 `promptTemplateName` `string` 選填。用於提示詞篩選的 Model Armor 範本資源名稱。

Model Armor 範本是一組自訂篩選條件與閾值，用於定義 Model Armor 篩選內容的方式。若有指定，Model Armor 會在提示詞傳送至模型之前，先使用此範本檢查使用者的提示詞是否有安全與防護風險。

名稱格式必須為 `projects/{project}/locations/{location}/templates/{template}`。
`responseTemplateName` `string` 選填。用於回應篩選的 Model Armor 範本資源名稱。

Model Armor 範本是一組自訂篩選條件與閾值，用於定義 Model Armor 篩選內容的方式。若有指定，Model Armor 會在回應回傳給使用者之前，先使用此範本檢查模型的回應是否有安全與防護風險。

名稱格式必須為 `projects/{project}/locations/{location}/templates/{template}`。

| JSON 表示法 |
|---|
| ``` { "promptTemplateName": string, "responseTemplateName": string } ``` |
