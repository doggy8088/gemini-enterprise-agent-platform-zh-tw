---
title: "方法：projects.locations.endpoints.directPredict"
original_title: "Method: projects.locations.endpoints.directPredict"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/directPredict"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.endpoints.directPredict

對 Vertex 第一方產品與框架的 gRPC 模型伺服器執行一元線上預測請求。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:directPredict`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `inputs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`)`` 預測輸入。
`parameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`)`` 控管預測的參數。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/directPredict#google.cloud.aiplatform.v1beta1.PredictionService.DirectPredict` 的回應訊息。

若成功，回應主體包含以下結構的資料：
欄位 `outputs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`)`` 預測輸出。
`parameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`)`` 控管預測的參數。

| JSON 表示法 |
|---|
| ``` { "outputs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`) } ], "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Tensor`) } } ``` |

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).