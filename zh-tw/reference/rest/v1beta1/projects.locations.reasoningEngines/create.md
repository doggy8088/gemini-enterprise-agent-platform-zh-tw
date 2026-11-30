---
title: "方法：projects.locations.reasoningEngines.create"
original_title: "Method: projects.locations.reasoningEngines.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/create"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.create

建立推理引擎。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/reasoningEngines`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 ReasoningEngine 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#ReasoningEngine` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `parent` 資源：

- `aiplatform.reasoningEngines.create`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
