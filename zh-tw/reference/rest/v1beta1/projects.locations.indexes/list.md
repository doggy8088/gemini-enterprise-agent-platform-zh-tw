---
title: "方法：projects.locations.indexes.list"
original_title: "Method: projects.locations.indexes.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.indexes.list

列出某個 Location 中的 Index。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/indexes`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 Index 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 標準清單篩選條件。
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。通常透過上一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/list#google.cloud.aiplatform.v1beta1.IndexService.ListIndexes` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/list#body.ListIndexesResponse.FIELDS.next_page_token` 取得。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以半形逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/list#google.cloud.aiplatform.v1beta1.IndexService.ListIndexes` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `indexes[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#Index`)`` 所請求頁面中的 Index 清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。將其傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "indexes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#Index`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要對 `parent` 資源具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.indexes.list`

如需詳細資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
