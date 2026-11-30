---
title: "方法：projects.locations.reasoningEngines.sandboxEnvironments/bidiExecute"
original_title: "Method: projects.locations.reasoningEngines.sandboxEnvironments/bidiExecute"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/bidiExecute"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.sandboxEnvironments.bidiExecute

使用沙箱環境以雙向串流執行。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:bidiExecute`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要執行的沙箱環境的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sandboxEnvironments/{sandboxEnvironment}`

### 請求主體

請求主體包含的資料具有下列結構：
欄位 `inputs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk`)`` 必填。沙箱環境的輸入。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/bidiExecute#google.cloud.aiplatform.v1beta1.SandboxEnvironmentExecutionService.BidiExecuteSandboxEnvironment` 的回應訊息。

若成功，回應主體包含的資料具有下列結構：
欄位 `outputs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk`)`` 沙箱環境的輸出。

| JSON 表示法 |
|---|
| ``` { "outputs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk`) } ] } ``` |

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.sandboxEnvironments.execute`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。