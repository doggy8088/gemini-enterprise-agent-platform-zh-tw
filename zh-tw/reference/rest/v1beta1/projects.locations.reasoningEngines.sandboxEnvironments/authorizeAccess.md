---
title: "方法：projects.locations.reasoningEngines.sandboxEnvironments/authorizeAccess"
original_title: "Method: projects.locations.reasoningEngines.sandboxEnvironments/authorizeAccess"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/authorizeAccess"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.sandboxEnvironments.authorizeAccess

檢查呼叫者是否有權存取沙箱環境。

授權完全由 API 基礎架構依據下方的 `method_policy` 執行；處理常式為無操作。成功的回應表示呼叫者擁有指定沙箱的 `sandboxEnvironments.execute` 權限。此方法由沙箱資料平面 Proxy 使用，該 Proxy 會轉發呼叫者的憑證，且僅在成功時才代理流量。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:authorizeAccess`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要授權存取的沙箱環境的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sandboxEnvironments/{sandboxEnvironment}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.sandboxEnvironments.execute`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。