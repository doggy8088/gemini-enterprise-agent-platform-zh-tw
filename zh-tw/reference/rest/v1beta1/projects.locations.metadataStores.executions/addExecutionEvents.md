---
title: "方法：projects.locations.metadataStores.executions.addExecutionEvents"
original_title: "Method: projects.locations.metadataStores.executions.addExecutionEvents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/addExecutionEvents"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.metadataStores.executions.addExecutionEvents

將事件新增至指定的 Execution。事件表示 Artifact 是否用作 Execution 的輸入或輸出。若 Execution 與 Artifact 之間已存在事件，系統會略過該事件。

### 端點

post `https://{service-endpoint}/v1beta1/{execution}:addExecutionEvents`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`execution` `string` 必填。事件與 Artifact 連接的 Execution 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}`

### 請求主體

請求主體包含的資料結構如下：
欄位 `events[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Event`)`` 要建立並新增的事件。

### 回應主體

若成功，回應主體為空。

### IAM 權限

在 `execution` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.executions.addExecutionEvents`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
