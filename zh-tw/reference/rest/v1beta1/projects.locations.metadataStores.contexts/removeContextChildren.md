---
title: "方法：projects.locations.metadataStores.contexts.removeContextChildren"
original_title: "Method: projects.locations.metadataStores.contexts.removeContextChildren"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/removeContextChildren"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.metadataStores.contexts.removeContextChildren

從父 Context 移除一組子 Context。若任何子 Context 未加入父 Context，系統會直接略過。

### 端點

post `https://{service-endpoint}/v1beta1/{context}:removeContextChildren`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`context` `string` 必填。父 Context 的資源名稱。

格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}`

### 請求主體

請求主體包含的資料結構如下：
欄位 `childContexts[]` `string` 子 Context 的資源名稱。

### 回應主體

若成功，回應主體為空。

### IAM 權限

在 `context` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.contexts.addContextChildren`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
