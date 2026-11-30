---
title: "方法：projects.locations.featureOnlineStores.featureViews.list"
original_title: "Method: projects.locations.featureOnlineStores.featureViews.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/list"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.list

列出指定 FeatureOnlineStore 中的 FeatureView。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/featureViews`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 FeatureView 的 FeatureOnlineStore 資源名稱。格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}`

### 查詢參數

`filter` `string` 列出符合篩選運算式的 FeatureView。支援下列篩選條件：

- `createTime`：支援 `=`、`!=`、`<`、`>`、`>=` 與 `<=` 比較。值必須為 RFC 3339 格式。
- `updateTime`：支援 `=`、`!=`、`<`、`>`、`>=` 與 `<=` 比較。值必須為 RFC 3339 格式。
- `labels`：支援鍵值相等以及鍵存在與否。

範例：

- `createTime > \"2020-01-31T15:30:00.000000Z\" OR
  updateTime > \"2020-01-31T15:30:00.000000Z\"` --\> 於 2020-01-31T15:30:00.000000Z 之後建立或更新的 FeatureView。
- `labels.active = yes AND labels.env = prod` --\> 同時具有 (active: yes) 與 (env: prod) 標籤的 FeatureView。
- `labels.env: *` --\> 具有以 'env' 為鍵的標籤的任何 FeatureView。
`pageSize` `integer` 要傳回的 FeatureView 數量上限。服務傳回的數量可能少於此值。如果未指定，最多會傳回 1000 個 FeatureView。最大值為 1000；超過 1000 的值會被強制設為 1000。
`pageToken` `string` 從先前的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/list#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.ListFeatureViews` 呼叫收到的頁面 token。提供此 token 可擷取後續頁面。

分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/list#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.ListFeatureViews` 的所有其他參數，必須與提供頁面 token 的那次呼叫一致。
`orderBy` `string` 以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。

支援的欄位：

- `featureViewId`
- `createTime`
- `updateTime`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/list#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.ListFeatureViews` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `featureViews[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#FeatureView`)`` 符合請求的 FeatureView。
`nextPageToken` `string` 可做為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/list#body.QUERY_PARAMETERS.page_token` 傳送以擷取下一頁的 token。如果省略這個欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "featureViews": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#FeatureView`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViews.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
