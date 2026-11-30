---
title: "方法：projects.locations.featureGroups.featureMonitors.list"
original_title: "Method: projects.locations.featureGroups.featureMonitors.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.featureGroups.featureMonitors.list

列出指定專案與位置中的 FeatureGroup。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/featureMonitors`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 FeatureMonitor 的 FeatureGroup 資源名稱。格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}`

### 查詢參數

`filter` `string` 列出符合篩選運算式的 FeatureMonitor。支援下列欄位：

- `createTime`：支援 `=`、`!=`、`<`、`>`、`<=` 與 `>=` 比較。值必須為 RFC 3339 格式。
- `updateTime`：支援 `=`、`!=`、`<`、`>`、`<=` 與 `>=` 比較。值必須為 RFC 3339 格式。
- `labels`：支援鍵值相等與鍵存在性比對。

範例：

- `createTime > "2020-01-01" OR updateTime > "2020-01-01"` 2020-01-01 之後建立或更新的 FeatureMonitor。
- `labels.env = "prod"` 標籤 "env" 設為 "prod" 的 FeatureGroup。
`pageSize` `integer` 要傳回的 FeatureGroup 數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 100 個 FeatureMonitor。最大值為 100；大於 100 的值會被強制調整為 100。
`pageToken` `string` 從先前 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/list#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatureMonitors` 呼叫收到的分頁 token。提供此 token 以擷取下一頁。

分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/list#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatureMonitors` 的所有其他參數都必須與提供分頁 token 的那次呼叫相符。
`orderBy` `string` 要排序的欄位清單（以逗號分隔），依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。支援的欄位：

- `createTime`
- `updateTime`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/list#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatureMonitors` 的回應訊息。

若成功，回應主體包含的資料結構如下：
欄位 `featureMonitors[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors#FeatureMonitor`)`` 符合請求的 FeatureMonitor。
`nextPageToken` `string` 可傳送為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/list#body.QUERY_PARAMETERS.page_token` 以擷取下一頁的 token。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "featureMonitors": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors#FeatureMonitor`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureMonitors.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
