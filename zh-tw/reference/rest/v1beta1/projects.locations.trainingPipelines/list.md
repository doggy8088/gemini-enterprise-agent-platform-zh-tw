---
title: "方法：projects.locations.trainingPipelines.list"
original_title: "Method: projects.locations.trainingPipelines.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.trainingPipelines.list

列出某個 Location 中的 TrainingPipelines。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/trainingPipelines`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 TrainingPipelines 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 標準清單篩選器。

支援的欄位：

- `displayName` 支援 `=`、`!=` 比較，以及 `:` 萬用字元。
- `state` 支援 `=`、`!=` 比較。
- `trainingTaskDefinition` 支援 `=`、`!=` 比較，以及 `:` 萬用字元。
- `createTime` 支援 `=`、`!=`、`<`、`<=`、`>`、`>=` 比較。`createTime` 必須採用 RFC 3339 格式。
- `labels` 支援一般對應函式，亦即：`labels.key=value` - key:value 相等 \`labels.key:\* - key 存在

使用篩選器的部分範例如下：

- `state="PIPELINE_STATE_SUCCEEDED" AND displayName:"my_pipeline_*"`
- `state!="PIPELINE_STATE_FAILED" OR displayName="my_pipeline"`
- `NOT displayName="my_pipeline"`
- `createTime>"2021-05-18T00:00:00Z"`
- `trainingTaskDefinition:"*automlTextClassification*"`
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/list#google.cloud.aiplatform.v1beta1.PipelineService.ListTrainingPipelines` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/list#body.ListTrainingPipelinesResponse.FIELDS.next_page_token` 取得。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/list#google.cloud.aiplatform.v1beta1.PipelineService.ListTrainingPipelines` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `trainingPipelines[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline`)`` 所請求頁面中的 TrainingPipelines 清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "trainingPipelines": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.trainingPipelines.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
