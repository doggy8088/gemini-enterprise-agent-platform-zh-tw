---
title: "方法：projects.locations.modelMonitors.modelMonitoringJobs.list"
original_title: "Method: projects.locations.modelMonitors.modelMonitoringJobs.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.modelMonitors.modelMonitoringJobs.list

列出 ModelMonitoringJobs。呼叫者可以依照 [AIP-159](https://google.aip.dev/159)，在父項中使用「-」（連字號或破折號字元）作為萬用字元來取代 modelMonitor ID，藉此跨多個 Monitor 讀取。格式：`projects/{projectId}/locations/{location}/moodelMonitors/-/modelMonitoringJobs`

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/modelMonitoringJobs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。ModelMonitoringJob 的父項。格式：`projects/{project}/locations/{location}/modelMonitors/{modelMonitor}`

### 查詢參數

`filter` `string` 標準清單篩選器。詳情請參閱 [AIP-160](https://google.aip.dev/160)。
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs/list#google.cloud.aiplatform.v1beta1.ModelMonitoringService.ListModelMonitoringJobs` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `modelMonitoringJobs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob`)`` 符合請求中所指定篩選條件的 ModelMonitoringJobs 清單。
`nextPageToken` `string` 標準清單下一頁 token。

| JSON 表示法 |
|---|
| ``` { "modelMonitoringJobs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors.modelMonitoringJobs#ModelMonitoringJob`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelMonitoringJobs.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
