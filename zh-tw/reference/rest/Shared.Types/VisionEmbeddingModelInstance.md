---
title: "VisionEmbeddingModelInstance"
original_title: "VisionEmbeddingModelInstance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelInstance"
lastmod: "2026-09-01T18:06:28+00:00"
---

向視覺模型請求嵌入的輸入格式。嵌入是一串數字，代表文字、圖片或影片的語義。嵌入可用於許多應用，例如搜尋相似圖片或取得推薦內容。每個執行個體必須恰好指定 `text`、`image` 或 `video` 其中一個欄位。
欄位 `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelInstance#Image`)`` 要產生嵌入的圖片。
`text` `string` 要產生嵌入的文字。
`video` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelInstance#Video`)`` 要產生嵌入的影片。

| JSON 表示法 |
|---|
| ``` { "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelInstance#Image`) }, "text": string, "video": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelInstance#Video`) } } ``` |

## Image

表示用於產生嵌入的圖片輸入。
欄位 `mimeType` `string` 圖片的 MIME 類型。

支援的 MIME 類型如下：

- `image/jpeg`
- `image/png`
`data` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`bytesBase64Encoded` `string` 圖片經 base64 編碼的位元組。
`gcsUri` `string` 指向圖片檔案的 Cloud Storage URI。格式：`gs://bucket/object`
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, // data "bytesBase64Encoded": string, "gcsUri": string // Union type } ``` |

## Video

表示用於產生嵌入的影片輸入。
欄位 `videoSegmentConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelInstance#VideoSegmentConfig`)`` 處理影片片段的設定。如果有指定，就會為該片段產生嵌入。如果未指定，則會為整部影片產生嵌入。
`data` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`bytesBase64Encoded` `string` 影片經 base64 編碼的位元組。
`gcsUri` `string` 指向影片檔案的 Cloud Storage URI。格式：`gs://bucket/object`
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "videoSegmentConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VisionEmbeddingModelInstance#VideoSegmentConfig`) }, // data "bytesBase64Encoded": string, "gcsUri": string // Union type } ``` |

## VideoSegmentConfig

處理影片片段的設定。
欄位 `startOffsetSec` `integer` 影片片段的開始偏移量，以秒為單位。
`endOffsetSec` `integer` 影片片段的結束偏移量，以秒為單位。
`intervalSec` `integer` 要產生嵌入的影片間隔。`intervalSec` 的最小值為 4。如果間隔小於 4，會傳回 `InvalidArgumentError`。間隔的最大值沒有限制。不過，如果間隔大於 `min(videoLength, 120s)`，可能會影響產生嵌入的品質。

| JSON 表示法 |
|---|
| ``` { "startOffsetSec": integer, "endOffsetSec": integer, "intervalSec": integer } ``` |