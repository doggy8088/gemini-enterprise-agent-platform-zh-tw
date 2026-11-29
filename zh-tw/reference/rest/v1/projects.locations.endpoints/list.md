---
title: "方法：projects.locations.endpoints.list"
original_title: "Method: projects.locations.endpoints.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.endpoints.list

列出某個位置中的端點。

### 端點

get `https://{service-endpoint}/v1/{parent}/endpoints`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出端點的位置的資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 選填。篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。

- `endpoint` 支援 `=` 與 `!=`。`endpoint` 代表 Endpoint ID，也就是 Endpoint 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#Endpoint.FIELDS.name` 的最後一段。
- `displayName` 支援 `=` 與 `!=`。
- `labels` 支援一般對應函式，也就是：
  - `labels.key=value` - 鍵：值相等
  - `labels.key:*` 或 `labels:key` - 鍵存在
  - 包含空格的鍵必須加上引號。`labels."a key"`。
- `base_model_name` 僅支援 `=`。

部分範例：

- `endpoint=1`
- `displayName="myDisplayName"`
- `labels.myKey="myValue"`
- `baseModelName="text-bison"`
`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。通常透過上一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/list#google.cloud.aiplatform.v1.EndpointService.ListEndpoints` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/list#body.ListEndpointsResponse.FIELDS.next_page_token` 取得。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。
`orderBy` `string` 以逗號分隔的欄位清單，依遞增順序排序。在欄位名稱後使用「desc」表示遞減。支援的欄位：

- `displayName`
- `createTime`
- `updateTime`

範例：`displayName, createTime desc`。
`gdcZone` `string` 選填。為線上預測設定 Google Distributed Cloud (GDC) 環境。僅當 Endpoint 要部署在 GDC 環境中時才設定此欄位。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/list#google.cloud.aiplatform.v1.EndpointService.ListEndpoints` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `endpoints[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#Endpoint`)`` 請求頁面中的端點清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "endpoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#Endpoint`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
