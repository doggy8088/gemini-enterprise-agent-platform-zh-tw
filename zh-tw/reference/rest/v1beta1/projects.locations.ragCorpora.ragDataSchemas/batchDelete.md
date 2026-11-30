---
title: "方法：projects.locations.ragCorpora.ragDataSchemas.batchDelete"
original_title: "Method: projects.locations.ragCorpora.ragDataSchemas.batchDelete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/batchDelete"
lastmod: "2026-11-07T05:27:57+00:00"
---

**完整名稱**：projects.locations.ragCorpora.ragDataSchemas.batchDelete

批次刪除一個或多個 RagDataSchemas

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/ragDataSchemas:batchDelete`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要從中刪除 RagDataSchemas 的 RagCorpus 資源名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `names[]` `string` 必填。要刪除的 RagDataSchemas。一個批次最多可刪除 500 個結構描述。格式： `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}/ragDataSchemas/{ragDataSchema}`

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragCorpora.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。