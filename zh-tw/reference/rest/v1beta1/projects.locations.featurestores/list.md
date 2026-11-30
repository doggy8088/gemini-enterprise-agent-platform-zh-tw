---
title: "方法：projects.locations.featurestores.list"
original_title: "Method: projects.locations.featurestores.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.featurestores.list

列出指定專案和位置中的 Featurestores。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/featurestores`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 Featurestores 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 列出符合篩選器運算式的 featurestores。支援下列欄位：

- `createTime`：支援 `=`、`!=`、`<`、`>`、`<=` 和 `>=` 比較。值必須採用 RFC 3339 格式。
- `updateTime`：支援 `=`、`!=`、`<`、`>`、`<=` 和 `>=` 比較。值必須採用 RFC 3339 格式。
- `onlineServingConfig.fixed_node_count`：支援 `=`、`!=`、`<`、`>`、`<=` 和 `>=` 比較。
- `labels`：支援鍵值相等和鍵存在。

範例：

- `createTime > "2020-01-01" OR updateTime > "2020-01-01"` 在 2020-01-01 之後建立或更新的 Featurestores。
- `labels.env = "prod"` 標籤 "env" 設為 "prod" 的 Featurestores。
`pageSize` `integer` 要傳回的 Featurestores 數量上限。服務傳回的數量可能會少於這個值。若未指定，最多會傳回 100 個 Featurestores。最大值為 100；任何大於 100 的值都會被強制設為 100。
`pageToken` `string` 分頁 token，取自前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/list#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListFeaturestores` 呼叫。請提供此 token 以擷取下一頁。

進行分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/list#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListFeaturestores` 的所有其他參數都必須與提供分頁 token 的呼叫相符。
`orderBy` `string` 以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。支援的欄位：

- `createTime`
- `updateTime`
- `onlineServingConfig.fixed_node_count`
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/list#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListFeaturestores` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `featurestores[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores#Featurestore`)`` 符合請求的 Featurestores。
`nextPageToken` `string` 一個 token，可傳送至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/list#body.QUERY_PARAMETERS.page_token` 以擷取下一頁。若省略此欄位，則表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "featurestores": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores#Featurestore`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featurestores.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
