---
title: "方法：projects.locations.extensions.import"
original_title: "Method: projects.locations.extensions.import"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/import"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.extensions.import

匯入 Extension。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/extensions:import`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要匯入 Extension 的位置資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#Extension` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.extensions.import`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
