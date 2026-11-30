---
title: "方法：projects.locations.endpoints.directRawPredict"
original_title: "Method: projects.locations.endpoints.directRawPredict"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/directRawPredict"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.endpoints.directRawPredict

對自訂容器的 gRPC 模型伺服器執行一元線上預測請求。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:directRawPredict`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `methodName` `string` 呼叫以執行預測的 API 方法的完整名稱。

格式：`/namespace.Service/method/` 範例：`/tensorflow.serving.PredictionService/endpoints.predict`
`input` `string (https://developers.google.com/discovery/v1/type-format format)` 預測輸入。

Base64 編碼的字串。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/directRawPredict#google.cloud.aiplatform.v1beta1.PredictionService.DirectRawPredict` 的回應訊息。

若成功，回應主體包含以下結構的資料：
欄位 `output` `string (https://developers.google.com/discovery/v1/type-format format)` 預測輸出。

Base64 編碼的字串。

| JSON 表示法 |
|---|
| ``` { "output": string } ``` |

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).