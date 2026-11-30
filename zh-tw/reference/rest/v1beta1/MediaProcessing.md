---
title: "MediaProcessing"
original_title: "MediaProcessing"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaProcessing"
lastmod: "2026-09-03T16:04:13+00:00"
---

欄位 `type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`static` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaProcessing#StaticMediaProcessing`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // type "static": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/MediaProcessing#StaticMediaProcessing`) } // Union type } ``` |

## StaticMediaProcessing

欄位 `startOffset` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。片段開始時間。以十進位秒數加上 's' 後綴表示，例如 "10.5s"。不得為負值。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。例如：`"3.5s"`。
`endOffset` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。片段結束時間。以十進位秒數加上 's' 後綴表示，例如 "30s"。不得為負值；若已設定 `startOffset`，必須大於 `startOffset`。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。例如：`"3.5s"`。
`fps` `number` 選填。影片影格率取樣密度。

| JSON 表示法 |
|---|
| ``` { "startOffset": string, "endOffset": string, "fps": number } ``` |
