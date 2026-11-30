---
title: "方法：projects.locations.endpoints.chat.completions"
original_title: "Method: projects.locations.endpoints.chat.completions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints.chat/completions"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.endpoints.chat.completions

公開與 OpenAI 相容的聊天完成端點。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}/chat/completions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。請求提供預測服務的端點名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HttpBody` 的執行個體。

### 回應主體

若成功，回應是通用 HTTP 回應，其格式由此方法定義。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
