---
title: "方法：projects.locations.indexEndpoints.list"
original_title: "Method: projects.locations.indexEndpoints.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.indexEndpoints.list

列出 Location 中的 IndexEndpoints。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/indexEndpoints`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 IndexEndpoints 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 選用。用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。

- `indexEndpoint` 支援 = 與 !=。`indexEndpoint` 代表 IndexEndpoint 識別碼，亦即 IndexEndpoint 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint.FIELDS.name` 最後一個區段。
- `displayName` 支援 =、!= 與 regex()（使用 [re2](https://github.com/google/re2/wiki/Syntax) 語法）
- `labels` 支援一般對應函式，亦即：`labels.key=value` - key:value 相等 `labels.key:* or labels:key - key existence
  包含空格的鍵必須加上引號。`labels."a key"\`。

部分範例如下：\* `indexEndpoint="1"` \* `displayName="myDisplayName"` \* `regex(displayName, "^A") -> 顯示名稱以 A 開頭。
*`labels.myKey="myValue"\`
`pageSize` `integer` 選用。標準清單頁面大小。
`pageToken` `string` 選用。標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/list#google.cloud.aiplatform.v1beta1.IndexEndpointService.ListIndexEndpoints` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/list#body.ListIndexEndpointsResponse.FIELDS.next_page_token` 取得。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選用。指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/list#google.cloud.aiplatform.v1beta1.IndexEndpointService.ListIndexEndpoints` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `indexEndpoints[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint`)`` 所要求頁面中的 IndexEndpoints 清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "indexEndpoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#IndexEndpoint`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.indexEndpoints.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
