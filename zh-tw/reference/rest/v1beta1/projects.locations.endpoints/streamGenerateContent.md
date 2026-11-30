---
title: "方法：projects.locations.endpoints.streamGenerateContent"
original_title: "Method: projects.locations.endpoints.streamGenerateContent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/streamGenerateContent"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.endpoints.streamGenerateContent

使用多模態輸入產生內容，並支援串流。

### 端點

post `https://{service-endpoint}/v1beta1/{model}:streamGenerateContent`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`model` `string` 必填。要使用的發布者模型或微調模型端點的完整名稱。

發布者模型格式：`projects/{project}/locations/{location}/publishers/*/models/*`

微調模型端點格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content)`` 必填。與模型目前對話的內容。

對於單輪查詢，這是單一執行個體。對於多輪查詢，這是重複欄位，包含對話記錄與最新請求。
`cachedContent` `string` 選填。用來作為提供預測服務上下文的快取內容名稱。注意：僅用於明確快取，使用者可以控制快取內容（例如要快取哪些內容）並享有保證的成本節省。格式：`projects/{project}/locations/{location}/cachedContents/{cachedContent}`
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`)`` 選填。模型可用來產生下一個回應的 `Tools` 清單。

`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行模型知識與範圍以外的一項或一組動作。
`toolConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#ToolConfig`)`` 選填。工具設定。此設定適用於請求中提供的所有工具。
`labels` `map (key: string, value: string)` 選填。請求的使用者自訂中繼資料標籤。僅用於計費與報表。

標籤鍵與值的長度不得超過 63 個字元（Unicode 碼位），且只能包含小寫字母、數字字元、底線和連字號。允許使用國際字元。標籤值為選填。標籤鍵必須以字母開頭。
`safetySettings[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#SafetySetting`)`` 選填。每個請求用於封鎖不安全內容的設定。於 GenerateContentResponse.candidates 上強制執行。
`modelArmorConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#ModelArmorConfig`)`` 選填。使用 Model Armor 服務進行提示詞與回應清理的設定。若有提供，safetySettings 不得提供。
`generationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#GenerationConfig`)`` 選填。產生設定。
`systemInstruction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content)`` 選填。使用者為模型提供的系統指示。注意：parts 中應僅使用文字，且每個 part 中的內容會各自成為獨立段落。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateContentResponse` 執行個體的串流。

### IAM 權限

在 `model` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).