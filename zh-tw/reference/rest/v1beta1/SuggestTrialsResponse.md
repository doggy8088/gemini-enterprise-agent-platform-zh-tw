---
title: "SuggestTrialsResponse"
original_title: "SuggestTrialsResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SuggestTrialsResponse"
lastmod: "2026-06-09T17:57:20+00:00"
---

# SuggestTrialsResponse

以下項目的回應訊息：`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/suggest#google.cloud.aiplatform.v1beta1.VizierService.SuggestTrials`.
欄位 `trials[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial`)`` Trial 的清單。
`studyState` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies#State`)`` Study 的狀態。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 作業開始的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為標準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也會被接受。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 作業處理完成的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為標準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也會被接受。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.

| JSON 表示法 |
|---|
| ``` { "trials": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial`) } ], "studyState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies#State`), "startTime": string, "endTime": string } ``` |