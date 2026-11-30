---
title: "方法：projects.locations.metadataStores.contexts.addContextChildren"
original_title: "Method: projects.locations.metadataStores.contexts.addContextChildren"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/addContextChildren"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.metadataStores.contexts.addContextChildren

將一組 Contexts 新增為父系 Context 的子系 Context。若任何子系 Context 已新增至父系 Context，系統會直接略過。若此呼叫會建立循環，或導致任何 Context 擁有超過 10 個父系 Context，請求會失敗並傳回 INVALID_ARGUMENT 錯誤。

### 端點

post `https://{service-endpoint}/v1beta1/{context}:addContextChildren`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`context` `string` 必填。父系 Context 的資源名稱。

格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `childContexts[]` `string` 子系 Contexts 的資源名稱。

### 回應主體

若成功，回應主體為空。

### IAM 權限

在 `context` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.contexts.addContextChildren`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
