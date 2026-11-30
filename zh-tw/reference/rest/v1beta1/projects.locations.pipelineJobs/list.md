---
title: "方法：projects.locations.pipelineJobs.list"
original_title: "Method: projects.locations.pipelineJobs.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/list"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.pipelineJobs.list

列出某個位置中的 PipelineJob。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/pipelineJobs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 PipelineJob 的位置資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 列出符合篩選運算式的 PipelineJob。支援下列欄位：

- `pipelineName`：支援 `=` 與 `!=` 比較。
- `displayName`：支援 `=`、`!=` 比較與 `:` 萬用字元。
- `pipelineJobUserId`：支援 `=`、`!=` 比較與 `:` 萬用字元。例如，可以透過執行 displayName:"\*step\*" 來檢查 pipeline 的 displayName 是否包含 *step*。
- `state`：支援 `=` 與 `!=` 比較。
- `createTime`：支援 `=`、`!=`、`<`、`>`、`<=` 與 `>=` 比較。值必須採用 RFC 3339 格式。
- `updateTime`：支援 `=`、`!=`、`<`、`>`、`<=` 與 `>=` 比較。值必須採用 RFC 3339 格式。
- `endTime`：支援 `=`、`!=`、`<`、`>`、`<=` 與 `>=` 比較。值必須採用 RFC 3339 格式。
- `labels`：支援鍵值相等與鍵存在性檢查。
- `templateUri`：支援 `=`、`!=` 比較與 `:` 萬用字元。
- `templateMetadata.version`：支援 `=`、`!=` 比較與 `:` 萬用字元。

篩選運算式可以使用邏輯運算子（`AND` \& `OR`）組合。例如：`pipelineName="test" AND createTime>"2020-05-18T13:30:00Z"`。

定義篩選運算式的語法是依據 <https://google.aip.dev/160>。

範例：

- `createTime>"2021-05-18T00:00:00Z" OR
  updateTime>"2020-05-18T00:00:00Z"` 於 2020-05-18 00:00:00 UTC 之後建立或更新的 PipelineJob。
- `labels.env = "prod"` 標籤 "env" 設為 "prod" 的 PipelineJob。
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。通常是透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/list#google.cloud.aiplatform.v1beta1.PipelineService.ListPipelineJobs` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/list#body.ListPipelineJobsResponse.FIELDS.next_page_token` 取得。
`orderBy` `string` 以逗號分隔的排序欄位清單。預設排序順序為遞增順序。在欄位名稱後加上 "desc" 可改為遞減排序。您可以提供多個 orderBy 欄位，例如 "createTime desc, endTime"、"endTime, startTime, updateTime"。例如，使用 "createTime desc, endTime" 會先依建立時間遞減排序結果，若有多個工作具有相同的建立時間，再依結束時間遞增排序。若未指定 orderBy，將依預設順序排序，也就是依建立時間遞減排序。支援的欄位：

- `createTime`
- `updateTime`
- `endTime`
- `startTime`
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

適用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/list#google.cloud.aiplatform.v1beta1.PipelineService.ListPipelineJobs` 的回應訊息

若成功，回應主體包含具有以下結構的資料：
欄位 `pipelineJobs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob`)`` 所請求頁面中的 PipelineJob 清單。
`nextPageToken` `string` 用於擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "pipelineJobs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs#PipelineJob`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.pipelineJobs.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。