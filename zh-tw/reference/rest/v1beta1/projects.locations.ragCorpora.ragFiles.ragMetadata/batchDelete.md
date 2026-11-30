---
title: "方法：projects.locations.ragCorpora.ragFiles.ragMetadata.batchDelete"
original_title: "Method: projects.locations.ragCorpora.ragFiles.ragMetadata.batchDelete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/batchDelete"
lastmod: "2026-11-07T05:27:57+00:00"
---

**完整名稱**：projects.locations.ragCorpora.ragFiles.ragMetadata.batchDelete

批次刪除一或多個 RagMetadata。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/ragMetadata:batchDelete`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要從中刪除 RagMetadata 的 RagFile 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{ragCorpus}/ragFiles/{ragFile}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `names[]` `string` 必填。 要刪除的 RagMetadata。一批最多可刪除 500 個 Rag 中繼資料。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragFiles.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。