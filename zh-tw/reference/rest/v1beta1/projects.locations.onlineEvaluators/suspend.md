---
title: "方法：projects.locations.onlineEvaluators.suspend"
original_title: "Method: projects.locations.onlineEvaluators.suspend"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/suspend"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.onlineEvaluators.suspend

暫停 OnlineEvaluator。當 OnlineEvaluator 暫停後，在重新啟用前不會執行任何評估。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:suspend`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要暫停的 OnlineEvaluator 名稱。格式：projects/{project}/locations/{location}/onlineEvaluators/{id}。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.onlineEvaluators.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
