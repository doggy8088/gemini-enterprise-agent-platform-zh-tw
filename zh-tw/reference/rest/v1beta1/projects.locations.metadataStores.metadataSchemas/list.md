---
title: "方法：projects.locations.metadataStores.metadataSchemas.list"
original_title: "Method: projects.locations.metadataStores.metadataSchemas.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.metadataStores.metadataSchemas.list

列出 MetadataSchemas。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/metadataSchemas`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出其中 MetadataSchemas 的 MetadataStore。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}`

### 查詢參數

`pageSize` `integer` 要傳回的 MetadataSchemas 數量上限。服務傳回的數量可能較少。必須介於 1 至 100 之間（含端點值）。預設為 100。
`pageToken` `string` 頁面 token，取自前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas/list#google.cloud.aiplatform.v1beta1.MetadataService.ListMetadataSchemas` 呼叫。提供此 token 以擷取下一頁。

分頁時，所有其他提供的參數必須與提供頁面 token 的呼叫相符。（否則請求將失敗並傳回 INVALID_ARGUMENT 錯誤。）
`filter` `string` 用於篩選可用的 MetadataSchemas 以取得相符結果的查詢。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas/list#google.cloud.aiplatform.v1beta1.MetadataService.ListMetadataSchemas` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `metadataSchemas[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas#MetadataSchema`)`` 為該 MetadataStore 找到的 MetadataSchemas。
`nextPageToken` `string` 可傳送至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas/list#body.QUERY_PARAMETERS.page_token` 以擷取下一頁的 token。若未填入此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "metadataSchemas": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas#MetadataSchema`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.metadataSchemas.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
