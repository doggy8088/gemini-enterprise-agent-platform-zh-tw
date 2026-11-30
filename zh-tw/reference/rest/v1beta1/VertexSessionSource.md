---
title: "VertexSessionSource"
original_title: "VertexSessionSource"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/VertexSessionSource"
lastmod: "2026-07-02T09:36:04+00:00"
---

定義用來產生記憶的 Agent Engine 工作階段。若未提供 `scope`，範圍將從工作階段中擷取（亦即 {"userId": sesison.user_id}）。
欄位 `session` `string` 必填。要產生記憶的工作階段資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sessions/{session}`
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。定義應使用哪些工作階段事件來產生記憶的時間範圍。時間範圍的開始時間（含）。若未設定，開始時間無上限。

使用 RFC 3339，產生的輸出永遠會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。時間範圍的結束時間（不含）。若未設定，結束時間無上限。

使用 RFC 3339，產生的輸出永遠會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "session": string, "startTime": string, "endTime": string } ``` |
