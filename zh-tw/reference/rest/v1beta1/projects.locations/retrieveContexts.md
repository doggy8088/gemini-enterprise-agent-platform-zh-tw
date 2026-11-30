---
title: "方法：projects.locations.retrieveContexts"
original_title: "Method: projects.locations.retrieveContexts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/retrieveContexts"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.retrieveContexts

擷取與查詢相關的上下文。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}:retrieveContexts`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要從中擷取 RagContext 的位置資源名稱。使用者必須具備在專案中發出呼叫的權限。格式：`projects/{project}/locations/{location}`。

### 請求主體

請求主體包含具有下列結構的資料：
欄位 `query` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagQuery`)`` 必填。單一 RAG 擷取查詢。
`data_source` `Union type` 要擷取上下文的資料來源。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`vertexRagStore` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/retrieveContexts#VertexRagStore`)`` Vertex RagStore 的資料來源。
互斥欄位清單結束。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/retrieveContexts#google.cloud.aiplatform.v1beta1.VertexRagService.RetrieveContexts` 的回應訊息。

若成功，回應主體包含具有下列結構的資料：
欄位 `contexts` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagContexts`)`` 查詢的上下文。

| JSON 表示法 |
|---|
| ``` { "contexts": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagContexts`) } } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragCorpora.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## VertexRagStore

Vertex RagStore 的資料來源。
欄位 `ragCorpora[]
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

選填。已淘汰。請使用 ragResources 指定資料來源。
欄位 `ragResources[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/retrieveContexts#RagResource`)`` 選填。RAG 來源的表示法。可用於僅指定語料庫或 RAG 檔案。目前僅支援一個語料庫，或來自同一個語料庫的多個檔案。未來可能會開放支援多個語料庫。
`vectorDistanceThreshold
(deprecated)` `number`

> [!WARNING]
> This item is deprecated!

選填。僅傳回向量距離小於門檻的上下文。

| JSON 表示法 |
|---|
| ``` { "ragCorpora": [ string ], "ragResources": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/retrieveContexts#RagResource`) } ], "vectorDistanceThreshold": number } ``` |

## RagResource

RAG 資源的定義。
欄位 `ragCorpus` `string` 選填。RagCorpora 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`
`ragFileIds[]` `string` 選填。ragFileId。檔案應位於 ragCorpus 欄位所設定的同一個 ragCorpus 中。

| JSON 表示法 |
|---|
| ``` { "ragCorpus": string, "ragFileIds": [ string ] } ``` |