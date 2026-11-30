---
title: "方法：projects.locations.featurestores.entityTypes.list"
original_title: "Method: projects.locations.featurestores.entityTypes.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.list

列出指定 Featurestore 中的 EntityTypes。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/entityTypes`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 EntityTypes 的 Featurestore 資源名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}`

### 查詢參數

`filter` `string` 列出符合篩選運算式的 EntityTypes。支援下列篩選器：

- `createTime`：支援 `=`、`!=`、`<`、`>`、`>=` 和 `<=` 比較。值必須採用 RFC 3339 格式。
- `updateTime`：支援 `=`、`!=`、`<`、`>`、`>=` 和 `<=` 比較。值必須採用 RFC 3339 格式。
- `labels`：支援鍵值相等比較以及鍵存在比較。

範例：

- `createTime > \"2020-01-31T15:30:00.000000Z\" OR
  updateTime > \"2020-01-31T15:30:00.000000Z\"` --\> 在 2020-01-31T15:30:00.000000Z 之後建立或更新的 EntityTypes。
- `labels.active = yes AND labels.env = prod` --\> 同時具有 (active: yes) 與 (env: prod) 標籤的 EntityTypes。
- `labels.env: *` --\> 任何具有以「env」為鍵之標籤的 EntityType。
`pageSize` `integer` 要傳回的 EntityTypes 數量上限。服務傳回的數量可能會少於此值。若未指定，最多會傳回 1000 個 EntityTypes。最大值為 1000；任何大於 1000 的值都會強制轉為 1000。
`pageToken` `string` 從先前的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/list#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListEntityTypes` 呼叫收到的頁面 token。提供此值以擷取後續頁面。

進行分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/list#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListEntityTypes` 的所有其他參數，都必須與提供頁面 token 的呼叫相符。
`orderBy` `string` 以逗號分隔的排序欄位清單，以遞增順序排序。在欄位名稱後加上 "desc" 表示遞減。

支援的欄位：

- `entityTypeId`
- `createTime`
- `updateTime`
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/list#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListEntityTypes` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `entityTypes[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes#EntityType`)`` 符合請求的 EntityTypes。
`nextPageToken` `string` 可做為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/list#body.QUERY_PARAMETERS.page_token` 傳送以擷取下一頁的 token。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "entityTypes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes#EntityType`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.entityTypes.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
