---
title: "方法：projects.locations.models.list"
original_title: "Method: projects.locations.models.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.models.list

列出 Location 中的 Models。

### 端點

get `https://{service-endpoint}/v1/{parent}/models`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 Models 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。

- `model` 支援 = 與 !=。`model` 代表 Model ID，亦即 Model 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.name` 之最後一個區段。
- `displayName` 支援 = 與 !=
- `labels` 支援一般對應函式，亦即：
  - `labels.key=value` - key:value 相等
  - \`labels.key:\* or labels:key - key 存在
  - 包含空格的 key 必須加上引號。`labels."a key"`。
- `base_model_name` 僅支援 =

部分範例如下：

- `model=1234`
- `displayName="myDisplayName"`
- `labels.myKey="myValue"`
- `baseModelName="text-bison"`
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/list#google.cloud.aiplatform.v1.ModelService.ListModels` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/list#body.ListModelsResponse.FIELDS.next_page_token` 取得。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。
`orderBy` `string` 以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後方加上「desc」可改為遞減排序。支援的欄位：

- `displayName`
- `createTime`
- `updateTime`

範例：`displayName, createTime desc`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/list#google.cloud.aiplatform.v1.ModelService.ListModels` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `models[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model`)`` 所要求頁面中的 Models 清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "models": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
