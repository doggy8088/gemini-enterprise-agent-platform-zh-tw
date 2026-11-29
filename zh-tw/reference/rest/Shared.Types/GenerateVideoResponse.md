---
title: "GenerateVideoResponse"
original_title: "GenerateVideoResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse"
lastmod: "2026-09-01T18:06:28+00:00"
---

產生影片回應。
Fields `generatedSamples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#Media`)`` 產生的範例。
`raiMediaFilteredCount` `integer` 指出是否有任何影片因 RAI 政策遭到篩選。
`raiMediaFilteredReasons[]` `string` 若有 RAI 失敗原因，即會傳回。

| JSON 表示法 |
|---|
| ``` { "generatedSamples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#Media`) } ], "raiMediaFilteredCount": integer, "raiMediaFilteredReasons": [ string ] } ``` |

## Media

媒體。
Fields `type` `Union type` 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#Image`)`` 圖片。
`video` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#Video`)`` 影片
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // type "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#Image`) }, "video": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#Video`) } // Union type } ``` |

## Image

圖片。
Fields `encoding` `string` 圖片編碼，編碼為 "image/png" 或 "image/jpg"。
`imageRaiScores` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#ImageRAIScores`)`` 已產生圖片的 RAI 分數。
`raiInfo` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#RaiInfo`)`` 圖片的 RAI 資訊。
`semanticFilterResponse` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#SemanticFilterResponse`)`` 圖片的語意篩選資訊。
`text` `string` Imagen 的文字／擴充文字輸入。
`imageSize` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#ImageSize`)`` 圖片大小。圖片的大小。可以自行回報，或根據圖片位元組計算。
`content` `Union type` 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `image` `string (https://developers.google.com/discovery/v1/type-format format)` 原始位元組。

Base64 編碼的字串。
`uri` `string` 指向其他儲存空間的路徑（通常為 Google Cloud Storage）。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "encoding": string, "imageRaiScores": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#ImageRAIScores`) }, "raiInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#RaiInfo`) }, "semanticFilterResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#SemanticFilterResponse`) }, "text": string, "imageSize": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#ImageSize`) }, // content "image": string, "uri": string // Union type } ``` |

## ImageRAIScores

傳回的已產生圖片 RAI 分數。
Fields `agileWatermarkDetectionScore` `number` 圖片的 Agile 浮水印分數。

| JSON 表示法 |
|---|
| ``` { "agileWatermarkDetectionScore": number } ``` |

## RaiInfo

Next id: 6
Fields `raiCategories[]` `string` 要傳回的 RAI 類別資訊清單
`scores[]` `number` 對應至 RAI 類別的 RAI 分數清單。四捨五入至小數點後 1 位。
`blockedEntities[]` `string` 若偵測到封鎖清單中的項目，則為遭到封鎖的實體清單。
`modelName` `string` 用於索引至 RaiFilterConfig 對應表的模型名稱。可能是 [imagegeneration@002-006](mailto:imagegeneration@002-006)、imagen-3.0-... API 端點名稱，或用於對應至不同篩選設定（genselfie、ai_watermark）而非其 API 端點的內部名稱之一。

| JSON 表示法 |
|---|
| ``` { "raiCategories": [ string ], "scores": [ number ], "blockedEntities": [ string ], "modelName": string } ``` |

## SemanticFilterResponse

Fields `passedSemanticFilter` `boolean` 當 EditConfig 中開啟語意篩選設定時，便會加入此回應。它會回報此圖片是否通過語意篩選回應。若 passedSemanticFilter 為 false，系統會填入邊界框資訊，供使用者檢查語意篩選失敗的原因。
`namedBoundingBoxes[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#NamedBoundingBox`)`` 未通過語意篩選的邊界框類別標籤。邊界框座標。

| JSON 表示法 |
|---|
| ``` { "passedSemanticFilter": boolean, "namedBoundingBoxes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GenerateVideoResponse#NamedBoundingBox`) } ] } ``` |

## NamedBoundingBox

Fields `x1` `number` `x2` `number` `y1` `number` `y2` `number` `classes[]` `string` `entities[]` `string` `scores[]` `number`

| JSON 表示法 |
|---|
| ``` { "x1": number, "x2": number, "y1": number, "y2": number, "classes": [ string ], "entities": [ string ], "scores": [ number ] } ``` |

## ImageSize

圖片大小。
Fields `width` `integer` `height` `integer` `channels` `integer`

| JSON 表示法 |
|---|
| ``` { "width": integer, "height": integer, "channels": integer } ``` |

## Video

影片
Fields `encoding` `string` 影片編碼，例如 "video/mp4"。
`text` `string` Help Me Write 的文字／擴充文字輸入。
`content` `Union type` 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `video` `string (https://developers.google.com/discovery/v1/type-format format)` 原始位元組。

Base64 編碼的字串。
`uri` `string` 指向其他儲存空間的路徑（通常為 Google Cloud Storage）。
`encodedVideo` `string` Base 64 編碼的影片位元組。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "encoding": string, "text": string, // content "video": string, "uri": string, "encodedVideo": string // Union type } ``` |
