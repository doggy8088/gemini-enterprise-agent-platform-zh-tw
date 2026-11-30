---
title: "方法：projects.locations.featureGroups.featureMonitors.featureMonitorJobs.list"
original_title: "Method: projects.locations.featureGroups.featureMonitors.featureMonitorJobs.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/list"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featureGroups.featureMonitors.featureMonitorJobs.list

列出特徵監控作業。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/featureMonitorJobs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 FeatureMonitorJobs 的 FeatureMonitor 資源名稱。格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}/featureMonitors/{featureMonitor}`

### 查詢參數

`filter` `string` 選填。列出符合篩選運算式的 FeatureMonitorJobs。支援下列欄位：

- `createTime`：支援 `=`、`!=`、`<`、`>`、`<=` 與 `>=` 比較。值必須為

範例：

- `createTime > "2020-01-01"` 2020-01-01 之後建立的 FeatureMonitorJobs。
`pageSize` `integer` 選填。要傳回的 FeatureMonitorJobs 數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 100 個 FeatureMonitorJobs。最大值為 100；任何大於 100 的值都會被強制設為 100。
`pageToken` `string` 選填。頁面 token，取自前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/list#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatureMonitorJobs` 呼叫。提供此 token 以擷取下一頁。

分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/list#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatureMonitorJobs` 的所有其他參數，必須與提供頁面 token 的呼叫相符。
`orderBy` `string` 選填。以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後使用 "desc" 可改為遞減排序。支援的欄位：

- `createTime`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/list#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatureMonitorJobs` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `featureMonitorJobs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs#FeatureMonitorJob`)`` 符合請求的 FeatureMonitorJobs。
`nextPageToken` `string` 可傳送為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/list#body.QUERY_PARAMETERS.page_token` 以擷取下一頁的 token。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "featureMonitorJobs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs#FeatureMonitorJob`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureMonitorJobs.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
