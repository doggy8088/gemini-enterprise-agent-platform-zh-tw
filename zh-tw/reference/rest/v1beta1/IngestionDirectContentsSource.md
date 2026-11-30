---
title: "IngestionDirectContentsSource"
original_title: "IngestionDirectContentsSource"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/IngestionDirectContentsSource"
lastmod: "2026-07-31T18:03:29+00:00"
---

直接從請求擷取事件。
欄位 `events[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/IngestionDirectContentsSource#Event`)`` 必填。 要擷取的事件。

| JSON 表示法 |
|---|
| ``` { "events": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/IngestionDirectContentsSource#Event`) } ] } ``` |

## Event

要擷取的單一事件。
欄位 `content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。 事件的內容。
`eventId` `string` 選填。 事件的唯一識別碼。若具有相同 eventId 的事件被擷取多次，系統會將其去重複。
`eventTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。 事件發生的時間。若有提供，此時間戳記將用於排序串流中的事件。若未提供，將使用伺服器端擷取時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`.

| JSON 表示法 |
|---|
| ``` { "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) }, "eventId": string, "eventTime": string } ``` |