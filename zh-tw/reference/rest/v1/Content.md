---
title: "Content"
original_title: "Content"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content"
lastmod: "2026-11-03T20:07:38+00:00"
---

回應的內容。
欄位 `type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#TextContent`)`` `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#ImageContent`)`` `audio` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#AudioContent`)`` `document` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#DocumentContent`)`` `video` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#VideoContent`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // type "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#TextContent`) }, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#ImageContent`) }, "audio": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#AudioContent`) }, "document": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#DocumentContent`) }, "video": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#VideoContent`) } // Union type } ``` |

## TextContent

文字內容區塊。
欄位 `text` `string` 必填。文字內容。
`annotations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Annotation`)`` 模型產生內容的引用資訊。

| JSON 表示法 |
|---|
| ``` { "text": string, "annotations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Annotation`) } ] } ``` |

## ImageContent

圖片內容區塊。
欄位 `mimeTypeString` `string` 圖片的彈性 MIME 類型字串，取代 mimeType = 1。注意：GAOS 剖析器／序列化器中的專屬邏輯會將其對應至 "mimeType" JSON 鍵。
`resolution` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MediaResolution`)`` 媒體的解析度。
`data_or_uri` `Union type` 圖片內容。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` 圖片內容。

Base64 編碼的字串。
`uri` `string` 圖片的 URI。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeTypeString": string, "resolution": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MediaResolution`), // data_or_uri "data": string, "uri": string // Union type } ``` |

## AudioContent

音訊內容區塊。
欄位 `mimeTypeString` `string` 音訊的彈性 MIME 類型字串，取代 mimeType = 1。注意：GAOS 剖析器／序列化器中的專屬邏輯會將其對應至 "mimeType" JSON 鍵。
`channels` `integer` 音訊聲道的數量。
`sampleRate` `integer` 音訊的取樣率。
`data_or_uri` `Union type` 音訊內容。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` 音訊內容。

Base64 編碼的字串。
`uri` `string` 音訊的 URI。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeTypeString": string, "channels": integer, "sampleRate": integer, // data_or_uri "data": string, "uri": string // Union type } ``` |

## DocumentContent

文件內容區塊。
欄位 `mimeTypeString` `string` 文件的彈性 MIME 類型字串，取代 mimeType = 1。注意：GAOS 剖析器／序列化器中的專屬邏輯會將其對應至 "mimeType" JSON 鍵。
`data_or_uri` `Union type` 文件內容。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` 文件內容。

Base64 編碼的字串。
`uri` `string` 文件的 URI。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeTypeString": string, // data_or_uri "data": string, "uri": string // Union type } ``` |

## VideoContent

影片內容區塊。
欄位 `mimeTypeString` `string` 影片的彈性 MIME 類型字串，取代 mimeType = 1。注意：GAOS 剖析器／序列化器中的專屬邏輯會將其對應至 "mimeType" JSON 鍵。
`resolution` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MediaResolution`)`` 媒體的解析度。
`name` `string` 此內容區塊的使用者自訂名稱。模型可在最終回應中參照此名稱。
`data_or_uri` `Union type` 影片內容。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `data` `string (https://developers.google.com/discovery/v1/type-format format)` 影片內容。

Base64 編碼的字串。
`uri` `string` 影片的 URI。
互斥欄位結束。 `processing` `Union type` 模型處理此影片以利理解的方式。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `processingType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#Processing`)`` `processingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#MediaProcessing`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeTypeString": string, "resolution": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MediaResolution`), "name": string, // data_or_uri "data": string, "uri": string // Union type // processing "processingType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#Processing`), "processingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#MediaProcessing`) } // Union type } ``` |

## Processing

模型處理輸入媒體以利理解的方式。

| 列舉 ||
|---|---|
| `PROCESSING_UNSPECIFIED` | 預設值。使用模型專屬的處理方式（3.5 Pro 以上版本 --\> AGENTIC，較舊的模型 --\> STATIC） |
| `STATIC` | 固定速率影格擷取。所有影格皆放入上下文中。 |
| `AGENTIC` | 由模型驅動的動態導覽。 |

## MediaProcessing

欄位 `type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `static` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#StaticMediaProcessing`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // type "static": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content#StaticMediaProcessing`) } // Union type } ``` |

## StaticMediaProcessing

欄位 `startOffset` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。片段開始時間。以十進位秒數加上 's' 後綴表示，例如 "10.5s"。不得為負值。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。例如：`"3.5s"`。
`endOffset` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。片段結束時間。以十進位秒數加上 's' 後綴表示，例如 "30s"。不得為負值；若已設定 `startOffset`，必須大於 `startOffset`。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。例如：`"3.5s"`。
`fps` `number` 選填。影片影格率取樣密度。

| JSON 表示法 |
|---|
| ``` { "startOffset": string, "endOffset": string, "fps": number } ``` |