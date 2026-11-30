---
title: "方法：projects.locations.reasoningEngines.feedbackEntries.list"
original_title: "Method: projects.locations.reasoningEngines.feedbackEntries.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/list"
lastmod: "2026-07-07T08:59:22+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.feedbackEntries.list

列出 ReasoningEngine 中的 FeedbackEntry。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/feedbackEntries`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`parent` `string` 必填。要列出 FeedbackEntry 的 ReasoningEngine 資源名稱。

格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 查詢參數

`pageSize` `integer` 選填。每頁要傳回的 FeedbackEntry 數量上限。
`pageToken` `string` 選填。頁面 token，取自前一次 feedbackEntries.list 呼叫。
`filter` `string` 選填。標準清單篩選器。

支援的欄位：

- `sessionId`
- `userId`
- `feedbackType`
- `feedbackLabels`：支援 HAS 運算子（`:`）。例如：`feedbackLabels:"inaccurate"`。
- `createTime`
- `updateTime`

範例：`feedbackType="THUMBS_DOWN" AND feedbackLabels:"hallucination"`。
`orderBy` `string` 選填。以逗號分隔的欄位清單，用於排序結果，預設以遞增順序排序。在欄位名稱後加上 `desc`，可將該欄位改為遞減排序。

支援的欄位：

- `createTime`
- `updateTime`

範例：`createTime desc`。

### 請求主體

請求主體必須為空。

### 回應主體

feedbackEntries.list 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `feedbackEntries[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries#FeedbackEntry`)`` 符合請求的 FeedbackEntry 頁面。
`nextPageToken` `string` 用來擷取下一頁的 token。缺少此欄位表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "feedbackEntries": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries#FeedbackEntry`) } ], "nextPageToken": string } ``` |