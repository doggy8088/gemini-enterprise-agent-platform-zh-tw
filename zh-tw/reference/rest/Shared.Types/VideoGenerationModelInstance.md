---
title: "VideoGenerationModelInstance"
original_title: "VideoGenerationModelInstance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance"
lastmod: "2026-09-01T18:06:28+00:00"
---

影片產生預測請求的執行個體。
欄位 `prompt` `string` 要產生的影片的文字說明。提示詞應指定主題、風格，以及應出現在影片中的任何特定元素或動作。
`image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#Image`)`` 選填圖片，用於影片產生的起點，作為產生影片的第一個影格。如果提供 `image`，就無法使用 `video` 和 `referenceImages`。
`video` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#Video`)`` 選填輸入影片，用於影片產生的起點。如果提供 `video`，就無法使用 `image` 和 `referenceImages`。如果同時提供 `mask`，輸入影片會根據遮罩進行編輯。如果未提供 `mask`，輸入影片會延長長度。
`lastFrame` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#Image`)`` 用於產生影片最後一個影格的圖片。只有同時提供 `image` 時，才能使用這個欄位。
`cameraControl` `string` 要套用至產生影片的攝影機動作。只有同時提供 `image` 時，才能使用這個欄位。支援的值：- `fixed`：無攝影機動作。- `pan_left`：將攝影機向左平移。- `pan_right`：將攝影機向右平移。- `tilt_up`：將攝影機向上傾斜。- `tilt_down`：將攝影機向下傾斜。- `truck_left`：將攝影機向左橫移。- `truck_right`：將攝影機向右橫移。- `pedestal_up`：將攝影機向上升。- `pedestal_down`：將攝影機向下降低。- `push_in`：將攝影機推近主體。- `pull_out`：將攝影機拉離主體。
`mask` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#Mask`)`` 選填遮罩，要套用至輸入 `video`，適用於插入或移除物件或外擴等影片編輯工作。
`referenceImages[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#ReferenceImage`)`` 選填的參考圖片，用於引導影片產生。如果提供 `referenceImages`，也必須提供 `prompt`，且無法使用 `image`、`video` 和 `lastFrame`。最多可以提供 3 張 `asset` 圖片或 1 張 `style` 圖片。

| JSON 表示法 |
|---|
| ``` { "prompt": string, "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#Image`) }, "video": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#Video`) }, "lastFrame": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#Image`) }, "cameraControl": string, "mask": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#Mask`) }, "referenceImages": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#ReferenceImage`) } ] } ``` |

## Image

定義輸入圖片格式。
欄位 `mimeType` `string` 圖片的 MIME 類型。支援的 MIME 類型：- image/jpeg - image/png
`data` `Union type` 圖片資料。圖片可以 base64 編碼的位元組或 Google Cloud Storage URI 提供。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `bytesBase64Encoded` `string` 以 base64 編碼的圖片位元組。
`gcsUri` `string` 指向圖片檔案的 Google Cloud Storage URI。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, // data "bytesBase64Encoded": string, "gcsUri": string // Union type } ``` |

## Video

定義輸入影片格式。
欄位 `mimeType` `string` 影片的 MIME 類型。支援的 MIME 類型：- video/mov - video/mpeg - video/mp4 - video/mpg - video/avi - video/wmv - video/mpegps - video/flv
`data` `Union type` 影片資料。影片可以 base64 編碼的位元組或 Google Cloud Storage URI 提供。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `gcsUri` `string` 指向影片檔案的 Google Cloud Storage URI。
`bytesBase64Encoded` `string` 以 base64 編碼的影片位元組。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, // data "gcsUri": string, "bytesBase64Encoded": string // Union type } ``` |

## Mask

定義用於影片編輯的輸入遮罩格式。遮罩會指定影片或圖片中要修改或保留的區域。
欄位 `mimeType` `string` 遮罩的 MIME 類型。支援的 MIME 類型：- image/png - image/jpeg - image/webp - video/mov - video/mpeg - video/mp4 - video/mpg - video/avi - video/wmv - video/mpegps - video/flv
`maskMode` `string` 指定遮罩套用至輸入影片進行編輯的方式。對於 `insert`、`remove` 和 `remove_static` 模式，遮罩必須與輸入影片具有相同的長寬比。對於 `outpaint` 模式，遮罩可以是 9:16 或 16:9。支援的值：- `insert`：遮罩會定義輸入影片第一個影格中的矩形區域。`prompt` 中描述的物件會插入此區域，並出現在後續影格中。- `remove`：遮罩會識別第一個影格中要追蹤並從影片中移除的物件。- `remove_static`：遮罩會識別影片中的靜態區域，從該區域移除物件。- `outpaint`：遮罩會定義放置輸入影片的區域。此區域以外的範圍會根據 `prompt` 產生。外擴不支援影片遮罩。
`data` `Union type` 遮罩資料。遮罩可以 base64 編碼的位元組或 Google Cloud Storage URI 提供。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `bytesBase64Encoded` `string` 以 base64 編碼的遮罩位元組。
`gcsUri` `string` 指向遮罩檔案的 Google Cloud Storage URI。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "maskMode": string, // data "bytesBase64Encoded": string, "gcsUri": string // Union type } ``` |

## ReferenceImage

定義輸入參考圖片格式。參考圖片可提供額外背景資訊來引導影片產生，例如風格或素材。
欄位 `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#Image`)`` 參考圖片的圖片資料。
`referenceType` `string` 參考圖片的類型，定義其如何影響影片產生。支援的值：- `asset`：參考圖片會為產生的影片提供素材，例如場景、物件或角色。- `style`：參考圖片的美學特質（例如顏色、光線、質地）會用來定義產生影片的風格，例如 'anime'、'photography' 或 'origami'。

| JSON 表示法 |
|---|
| ``` { "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance#Image`) }, "referenceType": string } ``` |