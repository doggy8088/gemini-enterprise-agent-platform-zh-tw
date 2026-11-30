---
title: "方法：projects.locations.featureOnlineStores.featureViews.featureViewSyncs.list"
original_title: "Method: projects.locations.featureOnlineStores.featureViews.featureViewSyncs.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs/list"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.featureViewSyncs.list

列出指定 FeatureView 中的 FeatureViewSync。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/featureViewSyncs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要列出 FeatureViewSyncs 的 FeatureView 資源名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`

### 查詢參數

`filter` `string` 列出符合篩選器運算式的 FeatureViewSyncs。支援下列篩選器：

- `createTime`：支援 `=`、`!=`、`<`、`>`、`>=` 與 `<=` 比較。值必須採用 RFC 3339 格式。

範例：

- `createTime > \"2020-01-31T15:30:00.000000Z\"` --\> 建立時間晚於 2020-01-31T15:30:00.000000Z 的 FeatureViewSyncs。
`pageSize` `integer` 要傳回的 FeatureViewSyncs 數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 1000 個 FeatureViewSyncs。最大值為 1000；任何大於 1000 的值都會被強制設為 1000。
`pageToken` `string` 取自前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs/list#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.ListFeatureViewSyncs` 呼叫的頁面 token。提供此 token 以擷取下一頁。

進行分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs/list#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.ListFeatureViewSyncs` 的所有其他參數，都必須與提供頁面 token 的呼叫一致。
`orderBy` `string` 以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。

支援的欄位：

- `createTime`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs/list#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.ListFeatureViewSyncs` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `featureViewSyncs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs#FeatureViewSync`)`` 符合請求的 FeatureViewSyncs。
`nextPageToken` `string` 可傳送至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs/list#body.QUERY_PARAMETERS.page_token` 以擷取下一頁的 token。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "featureViewSyncs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs#FeatureViewSync`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViewSyncs.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。