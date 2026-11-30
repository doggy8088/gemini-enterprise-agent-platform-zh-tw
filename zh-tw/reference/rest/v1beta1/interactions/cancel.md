---
title: "方法：interactions.cancel"
original_title: "Method: interactions.cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/interactions/cancel"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：interactions.cancel

取消互動。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:cancel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要取消的互動名稱。格式：`interactions/{interaction}`。

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Interaction` 執行個體。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.interactions.cancel`

如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。