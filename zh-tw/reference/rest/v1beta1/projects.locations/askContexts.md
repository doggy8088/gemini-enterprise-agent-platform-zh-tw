---
title: "方法：projects.locations.askContexts"
original_title: "Method: projects.locations.askContexts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/askContexts"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.askContexts

RAG 代理式檢索詢問 API。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}:askContexts`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要從中擷取 RagContexts 的位置的資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `query` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagQuery`)`` 必填。單一 RAG 檢索查詢。
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`)`` 選填。要搭配 locations.askContexts 使用的工具。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/askContexts#google.cloud.aiplatform.v1beta1.VertexRagService.AskContexts` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `response` `string` 檢索回應。
`contexts` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagContexts`)`` 查詢的上下文。

| JSON 表示法 |
|---|
| ``` { "response": string, "contexts": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagContexts`) } } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragCorpora.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
