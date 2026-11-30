---
title: "方法：projects.locations.publishers.models.serverStreamingPredict"
original_title: "Method: projects.locations.publishers.models.serverStreamingPredict"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/serverStreamingPredict"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.publishers.models.serverStreamingPredict

執行伺服器端串流線上預測請求，以進行 Vertex LLM 串流。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:serverStreamingPredict`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。請求提供預測服務的端點名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `inputs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`)`` 預測輸入。
`parameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`)`` 控管預測的參數。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/StreamingPredictResponse` 執行個體的串流。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
