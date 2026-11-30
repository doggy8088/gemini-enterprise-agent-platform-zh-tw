---
title: "資源：FeedbackEntry"
original_title: "Resource: FeedbackEntry"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries"
lastmod: "2026-07-07T08:59:22+00:00"
---

## 資源：FeedbackEntry

FeedbackEntry 是一種資源，代表使用者針對與代理的對話所提供的意見回饋。
欄位 `name` `string` 識別碼。 資源名稱。由伺服器在建立時指派。

格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/feedbackEntries/{feedbackEntry}`
`sessionId` `string` 必填。 此意見回饋相關的工作階段 ID。
`eventId` `string` 必填。 此意見回饋相關的工作階段內事件 ID。
`feedbackType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries#FeedbackType`)`` 必填。 使用者提供的意見回饋的粗粒度類型。 必須設定為 `FEEDBACK_TYPE_UNSPECIFIED` 以外的值。
`feedbackLabels[]` `string` `feedbackText` `string` 選填。 使用者提供的定性自由格式意見。
`userId` `string` 選填。 呼叫端為提供意見回饋的使用者提供的識別碼。此欄位的語義（例如是不透明 token、雜湊值，還是使用者可見的識別碼）由呼叫的應用程式決定。
`source` `string` 選填。 意見回饋的來源介面。
`customMetadata` `map (key: string, value: string)` 選填。 與此意見回饋相關聯的其他鍵值中繼資料。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此項目建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此項目最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "name": string, "sessionId": string, "eventId": string, "feedbackType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries#FeedbackType`), "feedbackLabels": [ string ], "feedbackText": string, "userId": string, "source": string, "customMetadata": { string: string, ... }, "createTime": string, "updateTime": string } ``` |

## FeedbackType

使用者提供的意見回饋的粗粒度類型。

此列舉並非固定不變；未來可能會新增其他值，因此用戶端應妥善處理未知值。

| 列舉 ||
|---|---|
| `FEEDBACK_TYPE_UNSPECIFIED` | 這是預設值，表示尚未設定類型。 |
| `THUMBS_UP` | 表示正面意見回饋。 |
| `THUMBS_DOWN` | 表示負面意見回饋。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/create` | 建立新的 FeedbackEntry。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/delete` | 刪除 FeedbackEntry 及其相關聯的 FeedbackContext。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/get` | 依資源名稱擷取單一 FeedbackEntry。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/getFeedbackContext` | 擷取與 FeedbackEntry 相關聯的 FeedbackContext。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/list` | 列出 ReasoningEngine 中的 FeedbackEntry。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/patch` | 更新現有的 FeedbackEntry。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/updateFeedbackContext` | 更新與 FeedbackEntry 相關聯的 FeedbackContext。 |