---
title: "方法：publishers.models.countTokens"
original_title: "Method: publishers.models.countTokens"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/rest/v1/publishers.models/countTokens"
lastmod: "2026-06-09T17:57:15+00:00"
---

# 方法：publishers.models.countTokens

在快速模式中執行 token 計數。

### 端點

post `https://aiplatform.googleapis.com/v1/{model}:countTokens`

### 路徑參數

`model` `string` Required. 要求執行 token 計數的模型名稱。格式：`/publishers/google/models/*`

### 請求主體

請求主體包含下列結構的資料：
Fields `model` `string` Optional. 要求提供預測服務的發布者模型名稱。格式：`publishers/*/models/*`
`instances[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` Optional. 作為 token 計數呼叫輸入的執行個體。結構與基礎模型的預測結構相同。
`contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content`)`` Optional. 輸入內容。
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Tool`)`` Optional. 模型可用來產生下一個回應的 `Tools` 清單。

`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行動作或一組動作，這些動作超出模型的知識與範圍。
`systemInstruction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content`)`` Optional. 使用者提供給模型的系統指示。注意：各部分中應僅使用文字，且每個部分中的內容將位於個別段落中。
`generationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerationConfig`)`` Optional. 模型將用來產生回應的產生設定。

### 回應主體

如果成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CountTokensResponse` 的執行個體。
