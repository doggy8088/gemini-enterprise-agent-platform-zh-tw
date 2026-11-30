---
title: "方法：projects.locations.reasoningEngines.runtimeRevisions.list"
original_title: "Method: projects.locations.reasoningEngines.runtimeRevisions.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.runtimeRevisions.list

列出推理引擎中的執行階段修訂版本。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/runtimeRevisions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`parent` `string` 必填。要從中列出 ReasoningEngineRuntimeRevisions 的 ReasoningEngine 的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 查詢參數

`filter` `string` 選填。標準清單篩選器。詳情請參閱 [AIP-160](https://google.aip.dev/160)。
`pageSize` `integer` 選填。要傳回的 ReasoningEngineRuntimeRevisions 數量上限。服務傳回的數量可能會少於這個值。

若未指定，最多會傳回 50 個修訂版本。

最大值為 100；超過 100 的值將會被強制設為 100。
`pageToken` `string` 選填。標準清單分頁 token。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/list#google.cloud.aiplatform.v1beta1.ReasoningEngineRuntimeRevisionService.ListReasoningEngineRuntimeRevisions` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `reasoningEngineRuntimeRevisions[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions#ReasoningEngineRuntimeRevision`)`` 請求頁面中的 ReasoningEngineRuntimeRevisions 清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "reasoningEngineRuntimeRevisions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions#ReasoningEngineRuntimeRevision`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.reasoningEngineRuntimeRevisions.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。