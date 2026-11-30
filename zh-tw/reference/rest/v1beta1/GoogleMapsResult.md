---
title: "GoogleMapsResult"
original_title: "GoogleMapsResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsResult"
lastmod: "2026-08-01T02:42:00+00:00"
---

Google Maps 的結果。
欄位 `places[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsResult#Places`)`` 找到的地點。
`widgetContextToken` `string` Google Maps 小工具內容 token 的資源名稱。

| JSON 表示法 |
|---|
| ``` { "places": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GoogleMapsResult#Places`) } ], "widgetContextToken": string } ``` |

## Places

欄位 `placeId` `string` 地點的 ID，格式為 `places/{placeId}`。
`name` `string` 地點的標題。
`url` `string` 地點的 URI 參照。
`reviewSnippets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReviewSnippet`)`` 用來產生關於 Google Maps 中特定地點功能的答案的評論片段。

| JSON 表示法 |
|---|
| ``` { "placeId": string, "name": string, "url": string, "reviewSnippets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReviewSnippet`) } ] } ``` |
