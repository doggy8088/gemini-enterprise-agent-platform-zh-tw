---
title: "方法：projects.locations.metadataStores.executions.queryExecutionInputsAndOutputs"
original_title: "Method: projects.locations.metadataStores.executions.queryExecutionInputsAndOutputs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/queryExecutionInputsAndOutputs"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.metadataStores.executions.queryExecutionInputsAndOutputs

取得此 Execution 的輸入與輸出 Artifact 集合，以 LineageSubgraph 的形式呈現，該圖形亦包含 Execution 與連接事件。

### 端點

get `https://{service-endpoint}/v1beta1/{execution}:queryExecutionInputsAndOutputs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`execution` `string` 必填。要以 LineageSubgraph 形式擷取其輸入與輸出 Artifact 的 Execution 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/LineageSubgraph` 的執行個體。

### IAM 權限

在 `execution` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.executions.queryExecutionInputsAndOutputs`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
