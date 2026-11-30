---
title: "方法：projects.locations.metadataStores.contexts.addContextArtifactsAndExecutions"
original_title: "Method: projects.locations.metadataStores.contexts.addContextArtifactsAndExecutions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/addContextArtifactsAndExecutions"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.metadataStores.contexts.addContextArtifactsAndExecutions

將一組 Artifacts 與 Executions 新增至 Context。若任何 Artifact 或 Execution 已新增至 Context，系統會直接略過。

### 端點

post `https://{service-endpoint}/v1beta1/{context}:addContextArtifactsAndExecutions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`context` `string` 必填。Artifacts 與 Executions 所屬的 Context 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `artifacts[]` `string` 要歸屬於 Context 的 Artifacts 資源名稱。

格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}`
`executions[]` `string` 要與 Context 關聯的 Executions 資源名稱。

格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}`

### 回應主體

若成功，回應主體為空。

### IAM 權限

在 `context` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.contexts.addContextArtifactsAndExecutions`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
