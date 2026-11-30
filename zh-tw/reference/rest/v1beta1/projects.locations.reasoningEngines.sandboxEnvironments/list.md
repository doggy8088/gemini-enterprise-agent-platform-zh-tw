---
title: "方法：projects.locations.reasoningEngines.sandboxEnvironments.list"
original_title: "Method: projects.locations.reasoningEngines.sandboxEnvironments.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/list"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.sandboxEnvironments.list

列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironment`。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/sandboxEnvironments`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出沙箱環境的推理引擎的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 查詢參數

`filter` `string` 選填。標準清單篩選條件。詳情請參閱 [AIP-160](https://google.aip.dev/160)。
`pageSize` `integer` 選填。要傳回的 SandboxEnvironments 數量上限。服務傳回的數量可能會少於此值。若未指定，最多傳回 100 個 SandboxEnvironments。
`pageToken` `string` 選填。標準清單頁面 token，取自先前的 `sandboxEnvironments.list` 呼叫。提供此 token 可擷取下一頁。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/list#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.ListSandboxEnvironments` 的回應訊息。

若成功，回應主體包含的資料結構如下：
欄位 `sandboxEnvironments[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironment`)`` 符合請求的 SandboxEnvironments。
`nextPageToken` `string` token，可當作 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/list#body.QUERY_PARAMETERS.page_token` 傳送，以擷取下一頁。若無此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "sandboxEnvironments": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironment`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.sandboxEnvironments.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
