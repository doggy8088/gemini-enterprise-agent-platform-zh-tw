---
title: "方法：projects.locations.models.get"
original_title: "Method: projects.locations.models.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/get"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.models.get

取得 Model

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。Model 資源的名稱。格式：`projects/{project}/locations/{location}/models/{model}`

如要擷取模型的特定版本，請一併提供版本 ID 或版本別名。範例：`projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden` 若未指定版本 ID 或別名，系統會傳回「default」版本。「default」版本別名是在模型的第一個版本建立時產生的，之後可以移至其他版本。預設版本有且僅有一個。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
