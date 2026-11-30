---
title: "方法：projects.locations.reasoningEngines.executeCode"
original_title: "Method: projects.locations.reasoningEngines.executeCode"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/executeCode"
lastmod: "2026-07-10T18:06:00+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.executeCode

以無狀態方式執行程式碼。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:executeCode`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要執行的沙箱環境資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `inputs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk`)`` 必填。用於無狀態程式碼執行的輸入內容。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/executeCode#google.cloud.aiplatform.v1beta1.SandboxEnvironmentExecutionService.ExecuteCode` 的回應訊息。

若成功，回應主體包含以下結構的資料：
欄位 `outputs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk`)`` 來自沙箱環境的輸出內容。

| JSON 表示法 |
|---|
| ``` { "outputs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk`) } ] } ``` |
