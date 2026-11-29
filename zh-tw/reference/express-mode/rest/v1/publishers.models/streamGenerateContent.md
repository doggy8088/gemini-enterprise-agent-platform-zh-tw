---
title: "方法：publishers.models.streamGenerateContent"
original_title: "Method: publishers.models.streamGenerateContent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/rest/v1/publishers.models/streamGenerateContent"
lastmod: "2026-06-09T17:57:15+00:00"
---

# 方法：publishers.models.streamGenerateContent

在快速模式中，使用多模態輸入以串流方式產生內容。

### 端點

post `https://aiplatform.googleapis.com/v1/{model}:streamGenerateContent`

### 路徑參數

`model` `string` 必填。要使用的發布者模型的完整名稱。

發布者模型格式：`publishers/google/models/*`

### 請求主體

請求主體包含具有以下結構的資料：
欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content`)`` 必填。與模型的目前對話內容。

如果是單輪查詢，這是單一執行個體。如果是多輪查詢，這是重複欄位，包含對話記錄與最新請求。
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Tool`)`` 選填。模型可用來產生下一個回應的 `Tools` 清單。

`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行模型知識與範圍以外的動作或一組動作。
`toolConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#ToolConfig`)`` 選填。工具設定。此設定適用於請求中提供的所有工具。
`labels` `map (key: string, value: string)` 選填。請求的使用者自訂中繼資料標籤。僅用於計費與報表。

標籤鍵與值不得超過 63 個字元（Unicode 碼位），且只能包含小寫字母、數字字元、底線和連字號。允許使用國際字元。標籤值為選填。標籤鍵必須以字母開頭。
`safetySettings[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/SafetySetting`)`` 選填。每次請求封鎖不安全內容的設定。套用於 GenerateContentResponse.candidates。
`generationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerationConfig`)`` 選填。產生設定。
`systemInstruction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content`)`` 選填。使用者為模型提供的系統指示。注意：每個部分只能使用文字，且每個部分的內容會位於各自的段落中。

### 回應主體

如果成功，回應主體包含一串 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse` 執行個體。
