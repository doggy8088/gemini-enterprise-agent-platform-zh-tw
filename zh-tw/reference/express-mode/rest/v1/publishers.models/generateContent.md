---
title: "方法：publishers.models.generateContent"
original_title: "Method: publishers.models.generateContent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/rest/v1/publishers.models/generateContent"
lastmod: "2026-06-09T17:57:15+00:00"
---

# 方法：publishers.models.generateContent

在快速模式中使用多模態輸入產生內容。

### 端點

post `https://aiplatform.googleapis.com/v1/{model}:generateContent`

### 路徑參數

`model` `string` Required. 要使用的發布者模型的完整名稱。

發布者模型格式：`publishers/google/models/*`

### 請求主體

請求主體包含下列結構的資料：
Fields `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content`)`` Required. 與模型的目前對話內容。

對於單輪查詢，這是單一執行個體。對於多輪查詢，這是包含對話記錄與最新請求的重複欄位。
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Tool`)`` Optional. 模型可用來產生下一個回應的 `Tools` 清單。

`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行動作或一組動作，這些動作超出模型的知識與範圍。
`toolConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#ToolConfig`)`` Optional. 工具設定。此設定適用於請求中提供的所有工具。
`labels` `map (key: string, value: string)` Optional. 請求的使用者自訂中繼資料標籤。僅用於計費與報表。

label keys 和 values 不得超過 63 個字元（Unicode 碼位），且只能包含小寫字母、數字字元、底線和連字號。允許使用國際字元。label values 為選填。label keys 必須以字母開頭。
`safetySettings[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/SafetySetting`)`` Optional. 用於封鎖不安全內容的每項請求設定。於 GenerateContentResponse.candidates 強制執行。
`generationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerationConfig`)`` Optional. 產生設定。
`systemInstruction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content`)`` Optional. 使用者提供給模型的系統指示。注意：各部分中應僅使用文字，且每個部分中的內容將位於個別段落中。

### 回應主體

如果成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse` 的執行個體。
