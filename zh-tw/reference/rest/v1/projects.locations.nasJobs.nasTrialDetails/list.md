---
title: "方法：projects.locations.nasJobs.nasTrialDetails.list"
original_title: "Method: projects.locations.nasJobs.nasTrialDetails.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.nasJobs.nasTrialDetails.list

列出 NasJob 的頂尖 NasTrialDetails。

### 端點

get `https://{service-endpoint}/v1/{parent}/nasTrialDetails`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。NasJob 資源的名稱。格式：`projects/{project}/locations/{location}/nasJobs/{nasJob}`

### 查詢參數

`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails/list#google.cloud.aiplatform.v1.JobService.ListNasTrialDetails` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails/list#body.ListNasTrialDetailsResponse.FIELDS.next_page_token` 取得。

### 請求主體

請求主體必須為空。

### 回應主體

回應訊息，適用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails/list#google.cloud.aiplatform.v1.JobService.ListNasTrialDetails`

若成功，回應主體包含以下結構的資料：
欄位 `nasTrialDetails[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails#NasTrialDetail`)`` 請求頁面中頂尖 NasTrial 的清單。
`nextPageToken` `string` 用於擷取下一頁結果的 token。傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "nasTrialDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails#NasTrialDetail`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.nasTrialDetails.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
