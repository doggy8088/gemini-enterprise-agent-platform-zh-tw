---
title: "方法：projects.locations.models.listVersions"
original_title: "Method: projects.locations.models.listVersions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listVersions"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.models.listVersions

列出指定模型的版本。

### 端點

get `https://{service-endpoint}/v1beta1/{name}:listVersions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要列出版本的模型名稱。

### 查詢參數

`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listVersions#google.cloud.aiplatform.v1beta1.ModelService.ListModelVersions` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listVersions#body.ListModelVersionsResponse.FIELDS.next_page_token` 取得。
`filter` `string` 用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。

- `labels` 支援一般對應函式，亦即：
  - `labels.key=value` - key:value 相等
  - \`labels.key:\* or labels:key - key 存在
  - 包含空格的 key 必須加上引號。`labels."a key"`。

部分範例如下：

- `labels.myKey="myValue"`
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。
`orderBy` `string` 以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後方加上「desc」可改為遞減排序。支援的欄位：

- `createTime`
- `updateTime`

範例：`updateTime asc, createTime desc`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listVersions#google.cloud.aiplatform.v1beta1.ModelService.ListModelVersions` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `models[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model`)`` 所要求頁面中的 Model 版本清單。在傳回的 Model 名稱欄位中，將包含版本 ID，而非 regvision 標記。
`nextPageToken` `string` 用來擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listVersions#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "models": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
