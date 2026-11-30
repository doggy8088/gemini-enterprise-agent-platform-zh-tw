---
title: "資源：Session"
original_title: "Resource: Session"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：Session

工作階段包含使用者與 Vertex 代理之間的一組動作。
欄位 `name` `string` 識別碼。 工作階段的資源名稱。格式： 'projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sessions/{session}'.
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 工作階段建立時的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 工作階段更新時的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`displayName` `string` 選填。 工作階段的顯示名稱。
`labels` `map (key: string, value: string)` 含有使用者定義的中繼資料、用來整理您的工作階段的標籤。

標籤鍵和值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線和連字號。允許使用國際字元。

如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。
`sessionState` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。 工作階段專屬的記憶體，用於儲存重要的對話要點。
`userId` `string` 必填。 不可變更。 使用者提供的字串 ID
`expiration` `Union type` 工作階段的到期設定。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `expireTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。 這個工作階段被視為到期的時間戳記。這是 *一律* 在輸出時提供的，不論輸入時傳送了什麼內容。最小值為建立時間起算 24 小時。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`ttl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。 僅供輸入。 此工作階段的 TTL。最小值為 24 小時。

以秒為單位的持續時間，最多可有九位小數，並以 '`s`' 結尾。範例：`"3.5s"`。
互斥欄位到此結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "displayName": string, "labels": { string: string, ... }, "sessionState": { object }, "userId": string, // expiration "expireTime": string, "ttl": string // Union type } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/appendEvent` | 將事件附加至指定的工作階段。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/create` | 建立新的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session`。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/delete` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session` 的詳細資訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/get` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session` 的詳細資訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/list` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session`。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/patch` | 更新指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session`。 |