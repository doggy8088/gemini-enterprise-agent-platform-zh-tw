---
title: "Event"
original_title: "Event"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Event"
lastmod: "2026-06-09T17:57:15+00:00"
---

# Event

描述血緣圖中 Artifact 與 Execution 之間關係的邊。
欄位 `artifact` `string` 必填。事件中 Artifact 的相對資源名稱。
`execution` `string` 僅供輸出。事件中 Execution 的相對資源名稱。
`eventTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。事件發生的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`type` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Event#Type`)`` 必填。事件的類型。
`labels` `map (key: string, value: string)` 具有使用者定義的中繼資料、用於註解事件的標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 Event 最多可關聯 64 個使用者標籤（不含系統標籤）。

如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵會加上前置詞 "aiplatform.googleapis.com/"，且不可變更。

| JSON 表示法 |
|---|
| ``` { "artifact": string, "execution": string, "eventTime": string, "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Event#Type`), "labels": { string: string, ... } } ``` |

## Type

描述事件的 Artifact 是 Execution 的輸入還是輸出。

| 列舉 ||
|---|---|
| `TYPE_UNSPECIFIED` | 未指定是 Execution 的輸入還是輸出。 |
| `INPUT` | Execution 的輸入。 |
| `OUTPUT` | Execution 的輸出。 |
