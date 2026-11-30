---
title: "方法：projects.locations.tuningJobs.list"
original_title: "Method: projects.locations.tuningJobs.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/list"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.tuningJobs.list

列出某個位置的微調工作。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/tuningJobs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出微調工作的位置的資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 選填。標準清單篩選器。
`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。

通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/list#google.cloud.aiplatform.v1beta1.GenAiTuningService.ListTuningJobs` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/list#body.ListTuningJobsResponse.FIELDS.next_page_token` 取得。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/list#google.cloud.aiplatform.v1beta1.GenAiTuningService.ListTuningJobs` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `tuningJobs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningJob`)`` 符合請求的微調工作。
`nextPageToken` `string` 用來擷取下一頁結果的 token。

在後續的 \[GenAiTuningService.ListTuningJobs\] 呼叫中傳入此 token，以擷取下一頁的結果。

| JSON 表示法 |
|---|
| ``` { "tuningJobs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningJob`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tuningJobs.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
