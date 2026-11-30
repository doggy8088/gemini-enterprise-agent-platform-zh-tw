---
title: "方法：projects.locations.reasoningEngines.list"
original_title: "Method: projects.locations.reasoningEngines.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/list"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.list

列出某個位置中的推理引擎。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/reasoningEngines`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 ReasoningEngines 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 選填。標準清單篩選器。詳情請參閱 [AIP-160](https://google.aip.dev/160)。
`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/list#google.cloud.aiplatform.v1beta1.ReasoningEngineService.ListReasoningEngines` 的回應訊息

若成功，回應主體包含以下結構的資料：
欄位 `reasoningEngines[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#ReasoningEngine`)`` 所請求頁面中的 ReasoningEngines 清單。
`nextPageToken` `string` 用於擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "reasoningEngines": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines#ReasoningEngine`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `parent` 資源：

- `aiplatform.reasoningEngines.list`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
