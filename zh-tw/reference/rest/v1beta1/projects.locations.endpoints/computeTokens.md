---
title: "方法：projects.locations.endpoints.computeTokens"
original_title: "Method: projects.locations.endpoints.computeTokens"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/computeTokens"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.endpoints.computeTokens

根據輸入文字傳回 token 清單。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:computeTokens`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。要求取得 token 與 token ID 清單的 Endpoint 名稱。

### 請求主體

請求主體包含下列結構的資料：
欄位 `instances[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。作為 token 運算 API 呼叫輸入的執行個體。結構與文字模型的預測結構相同，即使是非文字模型，例如聊天模型或 Codey 模型。
`model` `string` 選填。要求提供預測服務的發布者模型名稱。格式：projects/{project}/locations/{location}/publishers/\*/models/\*
`contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。輸入內容。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ComputeTokensResponse` 的執行個體。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
