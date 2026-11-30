---
title: "方法：projects.locations.datasets.list"
original_title: "Method: projects.locations.datasets.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.datasets.list

列出 Location 中的資料集。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/datasets`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。資料集父系資源的名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。

- `displayName`：支援 = 與 !=
- `metadataSchemaUri`：支援 = 與 !=
- `labels` 支援一般對應函式，亦即：
  - `labels.key=value` - key:value 相等
  - \`labels.key:\* or labels:key - key 存在
  - 包含空格的 key 必須加上引號。`labels."a key"`。

部分範例如下：

- `displayName="myDisplayName"`
- `labels.myKey="myValue"`
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。
`orderBy` `string` 要排序的欄位清單，以逗號分隔，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。支援的欄位：

- `displayName`
- `createTime`
- `updateTime`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/list#google.cloud.aiplatform.v1beta1.DatasetService.ListDatasets` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `datasets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#Dataset`)`` 符合請求中指定篩選條件的資料集清單。
`nextPageToken` `string` 標準清單下一頁 token。

| JSON 表示法 |
|---|
| ``` { "datasets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#Dataset`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.datasets.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
