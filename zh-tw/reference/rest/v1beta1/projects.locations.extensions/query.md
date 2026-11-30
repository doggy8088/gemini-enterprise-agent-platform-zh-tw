---
title: "方法：projects.locations.extensions.query"
original_title: "Method: projects.locations.extensions.query"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/query"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.extensions.query

使用預設控制器查詢擴充功能。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:query`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。擴充功能的名稱（識別碼）；格式：`projects/{project}/locations/{location}/extensions/{extension}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。與模型的目前對話內容。

對於單輪查詢，這是單一執行個體。對於多輪查詢，這是重複欄位，包含對話記錄與最新請求。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/query#google.cloud.aiplatform.v1beta1.ExtensionExecutionService.QueryExtension` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `steps[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 擴充功能或 LLM 互動的步驟，可包含函式呼叫、函式回應或文字回應。最後一個步驟包含查詢的最終回應。
`failureMessage` `string` 失敗訊息（若有的話）。

| JSON 表示法 |
|---|
| ``` { "steps": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ], "failureMessage": string } ``` |

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.extensions.execute`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).