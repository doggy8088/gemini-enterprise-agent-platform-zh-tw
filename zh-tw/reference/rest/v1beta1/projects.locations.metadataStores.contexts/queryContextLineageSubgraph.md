---
title: "方法：projects.locations.metadataStores.contexts.queryContextLineageSubgraph"
original_title: "Method: projects.locations.metadataStores.contexts.queryContextLineageSubgraph"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/queryContextLineageSubgraph"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.metadataStores.contexts.queryContextLineageSubgraph

擷取指定 Context 內透過事件邊連接、以 LineageSubgraph 形式傳回的 Artifact 與 Execution。

### 端點

get `https://{service-endpoint}/v1beta1/{context}:queryContextLineageSubgraph`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`context` `string` 必填。Artifacts 與 Executions 應以 LineageSubgraph 形式擷取的 Context 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}`

若針對該 Context 傳回的 Artifact 數量、Execution 數量或事件數量超過 1000，請求可能會以 FAILED_PRECONDITION 錯誤失敗。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/LineageSubgraph` 的執行個體。

### IAM 權限

在 `context` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.contexts.queryContextLineageSubgraph`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
