---
title: "方法：projects.locations.augmentPrompt"
original_title: "Method: projects.locations.augmentPrompt"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/augmentPrompt"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**： projects.locations.augmentPrompt

根據輸入的提示詞，回傳來自 Vertex RagStore 的擴增提示詞，以引導 LLM 產生有根據的回應。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}:augmentPrompt`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要擴增提示詞的 Location 資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。 要擴增的輸入內容，目前僅支援文字格式。
`model` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/augmentPrompt#Model`)`` 選填。 後端已部署模型的中繼資料。
`data_source` `Union type` 用於擷取上下文的資料來源。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `vertexRagStore` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#VertexRagStore`)`` 選填。 從 Vertex RagStore 擷取上下文。
互斥欄位清單結束。

### 回應主體

locations.augmentPrompt 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `augmentedPrompt[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 擴增後的提示詞，目前僅支援文字格式。
`facts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Fact`)`` 從 RAG 資料來源擷取的事實。

| JSON 表示法 |
|---|
| ``` { "augmentedPrompt": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ], "facts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Fact`) } ] } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragCorpora.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## Model

後端已部署模型的中繼資料。
欄位 `model` `string` 選填。 使用者將傳送擴增提示詞以產生內容的模型。
`modelVersion` `string` 選填。 後端已部署模型的模型版本。

| JSON 表示法 |
|---|
| ``` { "model": string, "modelVersion": string } ``` |