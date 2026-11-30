---
title: "方法：projects.locations.modelDeploymentMonitoringJobs.list"
original_title: "Method: projects.locations.modelDeploymentMonitoringJobs.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.modelDeploymentMonitoringJobs.list

列出某個 Location 中的 ModelDeploymentMonitoringJobs。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/modelDeploymentMonitoringJobs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。ModelDeploymentMonitoringJob 的父項資源。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 標準清單篩選器。

支援的欄位：

- `displayName` 支援 `=`、`!=` 比較，以及 `:` 萬用字元。
- `state` 支援 `=`、`!=` 比較。
- `createTime` 支援 `=`、`!=`、`<`、`<=`、`>`、`>=` 比較。`createTime` 必須採用 RFC 3339 格式。
- `labels` 支援一般對應函式，亦即：`labels.key=value` - 鍵:值相等 \`labels.key:\* - 鍵存在

以下是使用篩選器的一些範例：

- `state="JOB_STATE_SUCCEEDED" AND displayName:"my_job_*"`
- `state!="JOB_STATE_FAILED" OR displayName="my_job"`
- `NOT displayName="my_job"`
- `createTime>"2021-05-18T00:00:00Z"`
- `labels.keyA=valueA`
- `labels.keyB:*`
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/list#google.cloud.aiplatform.v1beta1.JobService.ListModelDeploymentMonitoringJobs` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `modelDeploymentMonitoringJobs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringJob`)`` 符合請求中指定篩選器的 ModelDeploymentMonitoringJobs 清單。
`nextPageToken` `string` 標準 List 下一頁 token。

| JSON 表示法 |
|---|
| ``` { "modelDeploymentMonitoringJobs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringJob`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelDeploymentMonitoringJobs.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
