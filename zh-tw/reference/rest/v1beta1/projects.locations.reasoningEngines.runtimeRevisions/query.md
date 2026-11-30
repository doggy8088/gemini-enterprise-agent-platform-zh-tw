---
title: "方法：projects.locations.reasoningEngines.runtimeRevisions.query"
original_title: "Method: projects.locations.reasoningEngines.runtimeRevisions.query"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/query"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.runtimeRevisions.query

使用推理引擎進行查詢。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:query`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`name` `string` 必填。 要使用的 ReasoningEngine 資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `input` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。 使用者以 JSON 物件格式提供的輸入內容。範例包括文字查詢、函式呼叫參數、媒體位元組等。
`classMethod` `string` 選填。 要用於查詢的類別方法。此為選填項目，若未指定，預設為 "query"。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/QueryReasoningEngineResponse` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列其中一項 [IAM](https://cloud.google.com/iam/docs) 權限，視資源類型而定：

- `aiplatform.reasoningEngines.query`
- `aiplatform.reasoningEngineRuntimeRevisions.query`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。