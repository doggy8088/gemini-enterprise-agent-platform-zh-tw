---
title: "方法：projects.locations.reasoningEngines.asyncQuery"
original_title: "Method: projects.locations.reasoningEngines.asyncQuery"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/asyncQuery"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.asyncQuery

使用推理引擎執行非同步查詢。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:asyncQuery`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要使用的 ReasoningEngine 資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `inputGcsUri` `string` 選填。非同步查詢的輸入 Cloud Storage URI。若您未自備容器 (BYOC)，檔案內容應為 JSON 物件，其中包含一個 `input` 欄位，且與 `QueryReasoningEngineRequest` 的 `input` 欄位相符（例如 `{ "input": { "userId": "hello",
"message":"$QUERY"} }`）。對於 BYOC，檔案內容取決於 agent 應用程式。
`outputGcsUri` `string` 選填。非同步查詢的輸出 Cloud Storage URI。其中包含查詢的最終回應。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `name` 資源：

- `aiplatform.reasoningEngines.query`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。