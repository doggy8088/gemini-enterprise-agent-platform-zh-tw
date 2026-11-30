---
title: "方法：projects.locations.reasoningEngines.sandboxEnvironmentTemplates.create"
original_title: "Method: projects.locations.reasoningEngines.sandboxEnvironmentTemplates.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates/create"
lastmod: "2026-07-10T18:06:00+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.sandboxEnvironmentTemplates.create

在指定的推理引擎中建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#SandboxEnvironmentTemplate`。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/sandboxEnvironmentTemplates`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要在其中建立 SandboxEnvironmentTemplate 的推理引擎的資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`.

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#SandboxEnvironmentTemplate` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。