---
title: "方法：projects.locations.reasoningEngines.cancelAsyncQuery"
original_title: "Method: projects.locations.reasoningEngines.cancelAsyncQuery"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/cancelAsyncQuery"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.cancelAsyncQuery

取消 reasoningEngines.asyncQuery 作業。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:cancelAsyncQuery`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要使用的 ReasoningEngine 資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `operationName` `string` 必填。由 reasoningEngines.asyncQuery 傳回的 longrunning 作業名稱。格式：`projects/{project}/locations/{location}/operations/{operation}`

### 回應主體

若成功，回應主體為空。

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `name` 資源：

- `aiplatform.reasoningEngines.query`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
