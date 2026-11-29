---
title: "TimeSegment"
original_title: "TimeSegment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TimeSegment"
lastmod: "2026-06-09T17:56:58+00:00"
---

# TimeSegment

具有時間維度的 DataItem（例如影片）內的一段時間。
欄位 `startTimeOffset` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 時間區段的起始時間（含），以自 DataItem 起始時間起算的持續時間表示。

以秒為單位的持續時間，最多可有九位小數，結尾為「`s`」。範例：`"3.5s"`。
`endTimeOffset` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 時間區段的結束時間（不含），以自 DataItem 起始時間起算的持續時間表示。

以秒為單位的持續時間，最多可有九位小數，結尾為「`s`」。範例：`"3.5s"`。

| JSON representation |
|---|
| ``` { "startTimeOffset": string, "endTimeOffset": string } ``` |
