---
title: "方法：projects.locations.publishers.models.countTokens"
original_title: "Method: projects.locations.publishers.models.countTokens"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/countTokens"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.publishers.models.countTokens

執行 token 計數。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:countTokens`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。要求執行 token 計數的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `model` `string` 選填。要求提供預測服務的發布者模型名稱。格式：`projects/{project}/locations/{location}/publishers/*/models/*`
`instances[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。作為 token 計數呼叫輸入的執行個體。結構與基礎模型的預測結構相同。
`contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。輸入內容。
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`)`` 選填。模型可用來產生下一個回應的 `Tools` 清單。

`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行動作或一組動作，這些動作超出模型的知識與範圍。
`systemInstruction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。使用者提供給模型的系統指示。注意：各部分中應僅使用文字，且每個部分中的內容將位於個別段落中。
`generationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#GenerationConfig`)`` 選填。模型將用來產生回應的產生設定。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CountTokensResponse` 的執行個體。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
