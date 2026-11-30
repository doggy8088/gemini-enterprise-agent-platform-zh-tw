---
title: "方法：projects.locations.publishers.models.streamRawPredict"
original_title: "Method: projects.locations.publishers.models.streamRawPredict"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/streamRawPredict"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.publishers.models.streamRawPredict

使用任意 HTTP 承載執行串流線上預測。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:streamRawPredict`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。請求提供預測服務的端點名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` 或 `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `httpBody` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HttpBody`)`` 預測輸入。支援 HTTP 標頭與任意資料承載。

### 回應主體

若成功，回應為通用 HTTP 回應，其格式由方法定義。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
