---
title: "方法：projects.locations.reasoningEngines.sessions.list"
original_title: "Method: projects.locations.reasoningEngines.sessions.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/list"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.sessions.list

列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session`。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/sessions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出工作階段的位置資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 查詢參數

`pageSize` `integer` 選填。要傳回的工作階段數量上限。服務傳回的數量可能少於此值。若未指定，預設頁面大小為 100。超過 100 的值會以 100 為上限。
`pageToken` `string` 選填。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/list#body.ListSessionsResponse.FIELDS.next_page_token` 值，係由先前的 list `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/list#google.cloud.aiplatform.v1beta1.SessionService.ListSessions` 呼叫所傳回。
`filter` `string` 選填。標準清單篩選條件。支援的欄位：\* `displayName` \* `userId` \* `labels`

範例：`displayName="abc"`, `userId="123"`, `labels.key="value"`。
`orderBy` `string` 選填。以逗號分隔的排序欄位清單，依遞增順序排序。請在欄位名稱後使用 "desc" 表示遞減排序。支援的欄位：\* `createTime` \* `updateTime`

範例：`createTime desc`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/list#google.cloud.aiplatform.v1beta1.SessionService.ListSessions` 的回應訊息。

若成功，回應主體包含的資料結構如下：
欄位 `sessions[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session`)`` 符合請求的工作階段。
`nextPageToken` `string` token，可當作 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/list#body.QUERY_PARAMETERS.page_token` 傳送，以擷取下一頁。若無此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "sessions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要下列 [IAM](https://cloud.google.com/iam/docs) 權限，套用於 `parent` 資源：

- `aiplatform.sessions.list`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。