---
title: "方法：projects.locations.reasoningEngines.sessions.events.list"
original_title: "Method: projects.locations.reasoningEngines.sessions.events.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions.events/list"
lastmod: "2026-06-09T17:57:15+00:00"
---

# 方法：events.list

**完整名稱**：projects.locations.reasoningEngines.sessions.events.list

列出指定工作階段中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Event`。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/events`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要列出事件的工作階段資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sessions/{session}`

### 查詢參數

`pageSize` `integer` 選填。 要傳回的事件數量上限。服務傳回的數量可能會少於此值。若未指定，最多會傳回 100 個事件。這些事件會依時間戳記遞增排序。
`pageToken` `string` 選填。 上一個 list `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions.events/list#google.cloud.aiplatform.v1beta1.SessionService.ListEvents` 呼叫所傳回的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions.events/list#body.ListEventsResponse.FIELDS.next_page_token` 值。
`filter` `string` 選填。 標準清單篩選條件。支援的欄位： \* `timestamp` 範圍（例如 `timestamp>="2025-01-31T11:30:00-04:00"`，其中時間戳記採用 RFC 3339 格式）

更多詳細資訊，請參閱 [AIP-160](https://google.aip.dev/160)。
`orderBy` `string` 選填。 要依其排序的欄位清單，以半形逗號分隔，依遞增順序排序。在欄位名稱後使用 "desc" 可改為遞減排序。支援的欄位： \* `timestamp`

範例：`timestamp desc`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions.events/list#google.cloud.aiplatform.v1beta1.SessionService.ListEvents` 的回應訊息。

如果成功，回應主體會包含具有以下結構的資料：
欄位 `sessionEvents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent`)`` 符合請求的事件清單。依時間戳記遞增排序。
`nextPageToken` `string` 可將此 token 傳送為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions.events/list#body.QUERY_PARAMETERS.page_token` 以擷取下一頁。此欄位不存在表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "sessionEvents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent`) } ], "nextPageToken": string } ``` |