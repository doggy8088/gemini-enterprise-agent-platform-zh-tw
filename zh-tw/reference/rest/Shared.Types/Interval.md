---
title: "Interval"
original_title: "Interval"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval"
lastmod: "2026-06-09T17:56:50+00:00"
---

# Interval

代表一段時間區間，以時間戳記起點（含）與時間戳記終點（不含）編碼。

起點必須小於或等於終點。起點等於終點時，區間為空（不匹配任何時間）。起點與終點皆未指定時，區間匹配任何時間。
欄位 `startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 必要。區間的含括起點。

若已指定，符合此區間的時間戳記必須等於或晚於起點。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的位移亦可接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。區間的不含括終點。

若已指定，符合此區間的時間戳記必須早於終點。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的位移亦可接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "startTime": string, "endTime": string } ``` |
