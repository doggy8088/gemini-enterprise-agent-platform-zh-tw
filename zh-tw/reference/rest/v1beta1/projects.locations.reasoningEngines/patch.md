---
title: "方法：projects.locations.reasoningEngines.patch"
original_title: "Method: projects.locations.reasoningEngines.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/patch"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.patch

更新推理引擎。

### 端點

patch `https://{service-endpoint}/v1beta1/{reasoningEngine.name}`   
`PATCH https://{service-endpoint}/v1beta1/{reasoningEngine.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`reasoningEngine.name` `string` 識別碼。ReasoningEngine 的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指定要更新哪些欄位的遮罩。

這是以半形逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#ReasoningEngine` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `name` 資源：

- `aiplatform.reasoningEngines.update`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
