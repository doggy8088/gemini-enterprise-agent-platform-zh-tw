---
title: "方法：projects.locations.ragCorpora.ragDataSchemas.batchCreate"
original_title: "Method: projects.locations.ragCorpora.ragDataSchemas.batchCreate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/batchCreate"
lastmod: "2026-11-07T05:27:57+00:00"
---

**完整名稱**：projects.locations.ragCorpora.ragDataSchemas.batchCreate

批次建立一個或多個 RagDataSchemas

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/ragDataSchemas:batchCreate`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 RagDataSchemas 的 RagCorpus 資源名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `requests[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/batchCreate#CreateRagDataSchemaRequest`)`` 必填。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/create#google.cloud.aiplatform.v1beta1.VertexRagDataService.CreateRagDataSchema` 的請求訊息。一個批次最多可建立 500 個結構描述。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragCorpora.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## CreateRagDataSchemaRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/create#google.cloud.aiplatform.v1beta1.VertexRagDataService.CreateRagDataSchema` 的請求訊息。
欄位 `parent` `string` 必填。要在其中建立 RagDataSchema 的 RagCorpus 資源名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`
`ragDataSchema` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#RagDataSchema`)`` 必填。要建立的 RagDataSchema。
`ragDataSchemaId` `string` 選填。要用於 RagDataSchema 的 ID；若使用者選擇指定，將成為 RagDataSchema 資源名稱的最後一個組成部分。否則，RagDataSchema ID 將由系統產生。

此值長度上限為 63 個字元，有效字元為 /\[a-z\]\[0-9\]-/。第一個字元必須是字母，最後一個字元可以是字母或數字。

| JSON 表示法 |
|---|
| ``` { "parent": string, "ragDataSchema": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#RagDataSchema`) }, "ragDataSchemaId": string } ``` |