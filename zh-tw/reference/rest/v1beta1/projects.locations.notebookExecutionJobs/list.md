---
title: "方法：projects.locations.notebookExecutionJobs.list"
original_title: "Method: projects.locations.notebookExecutionJobs.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs/list"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.notebookExecutionJobs.list

列出某個位置中的 NotebookExecutionJobs。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/notebookExecutionJobs`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`parent` `string` 必填。要列出 NotebookExecutionJobs 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 選填。用來篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。

- `notebookExecutionJob` 支援 = 與 !=。`notebookExecutionJob` 代表 NotebookExecutionJob ID。
- `displayName` 支援 =、!= 與 regex。
- `schedule` 支援 =、!= 與 regex。

部分範例：\* `notebookExecutionJob="123"` \* `notebookExecutionJob="my-execution-job"` \* `displayName="myDisplayName"` 與 `displayName=~"myDisplayNameRegex"`
`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs/list#google.cloud.aiplatform.v1beta1.NotebookService.ListNotebookExecutionJobs` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs/list#body.ListNotebookExecutionJobsResponse.FIELDS.next_page_token` 取得。
`orderBy` `string` 選填。以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。支援的欄位：

- `displayName`
- `createTime`
- `updateTime`

範例：`displayName, createTime desc`。
`view` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NotebookExecutionJobView`)`` 選填。NotebookExecutionJob 檢視。預設為 BASIC。

### 請求主體

請求主體必須為空。

### 回應主體

\[NotebookService.CreateNotebookExecutionJob\] 的回應訊息

若成功，回應主體包含具有以下結構的資料：
欄位 `notebookExecutionJobs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs#NotebookExecutionJob`)`` 所請求頁面中的 NotebookExecutionJobs 清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。請將其傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "notebookExecutionJobs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs#NotebookExecutionJob`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.notebookExecutionJobs.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。