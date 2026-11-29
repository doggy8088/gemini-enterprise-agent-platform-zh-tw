---
title: "執行 token 計數"
original_title: "countTokens"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/rest/v1beta1/publishers.models/countTokens"
lastmod: "2026-07-13T21:12:50+00:00"
---

在快速模式中執行 token 計數。

### 端點

post `https://aiplatform.googleapis.com/v1beta1/{model}:countTokens`

### 路徑參數

`model` `string` 必填。請求用來執行 token 計數的模型名稱。格式：`/publishers/google/models/*`

### 請求主體

請求主體包含具有以下結構的資料：
欄位 `model` `string` 選填。請求用來提供預測的發布者模型名稱。格式：`publishers/google/models/*`
`instances[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。作為 token 計數呼叫輸入的執行個體。結構描述與基礎模型的預測結構描述相同。
`contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。輸入內容。
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents#Tool`)`` 選填。模型可用來產生下一個回應的 `Tools` 清單。

`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行模型知識與範圍以外的動作或一組動作。
`systemInstruction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。使用者為模型提供的系統指示。注意：每個部分只能使用文字，且每個部分的內容會位於各自的段落中。
`generationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#GenerationConfig`)`` 選填。模型用來產生回應的產生設定。

### 回應主體

如果成功，回應主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CountTokensResponse` 執行個體。
