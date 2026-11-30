---
title: "方法：projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.list"
original_title: "Method: projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots/list"
lastmod: "2026-07-10T18:06:00+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.list

列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots#SandboxEnvironmentSnapshot`。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/sandboxEnvironmentSnapshots`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出沙箱環境的推理引擎的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 查詢參數

`filter` `string` 選填。標準清單篩選條件。詳情請參閱 [AIP-160](https://google.aip.dev/160)。
`pageSize` `integer` 選填。要傳回的 SandboxEnvironmentSnapshot 數量上限。服務傳回的數量可能會少於此值。若未指定，最多傳回 100 個 SandboxEnvironmentSnapshot。超過 100 的值會強制設為 100。
`pageToken` `string` 選填。標準清單頁面 token，取自先前的 `sandboxEnvironmentSnapshots.list` 呼叫。提供此 token 可擷取下一頁。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots/list#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.ListSandboxEnvironmentSnapshots` 的回應訊息。

若成功，回應主體包含的資料結構如下：
欄位 `sandboxEnvironmentSnapshots[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots#SandboxEnvironmentSnapshot`)`` 符合請求的 SandboxEnvironmentSnapshots。
`nextPageToken` `string` token，可當作 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots/list#body.QUERY_PARAMETERS.page_token` 傳送，以擷取下一頁。若無此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "sandboxEnvironmentSnapshots": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots#SandboxEnvironmentSnapshot`) } ], "nextPageToken": string } ``` |
