---
title: "GenerateVideoResponse"
original_title: "GenerateVideoResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateVideoResponse"
lastmod: "2026-06-09T17:56:54+00:00"
---

# GenerateVideoResponse

生成影片的回應。
欄位 `generatedSamples[]
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

已生成影片的雲端儲存 URI。
`raiMediaFilteredReasons[]` `string` 若有任何影片因 RAI 政策遭到篩選，傳回 RAI 失敗原因。
`raiMediaFilteredCount` `integer` 傳回是否有影片因 RAI 政策遭到篩選。

| JSON 表示法 |
|---|
| ``` { "generatedSamples": [ string ], "raiMediaFilteredReasons": [ string ], "raiMediaFilteredCount": integer } ``` |
