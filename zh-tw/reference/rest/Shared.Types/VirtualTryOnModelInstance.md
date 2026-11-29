---
title: "VirtualTryOnModelInstance"
original_title: "VirtualTryOnModelInstance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance"
lastmod: "2026-09-01T18:06:28+00:00"
---

虛擬試穿模型的媒體產生輸入格式。
欄位 `prompt` `string` 描述所需圖片的文字提示詞。
`productImages[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#ProductImage`)`` 必填。要讓人物試穿的單一產品圖片。
`personImage` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#PersonImage`)`` 要虛擬試穿服裝的人物圖片。

| JSON 表示法 |
|---|
| ``` { "prompt": string, "productImages": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#ProductImage`) } ], "personImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#PersonImage`) } } ``` |

## ProductImage

ProductImage 用於提供產品圖片及其相關的 Virtual Try On 設定選項。
欄位 `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#Image`)`` 必填。要讓人物虛擬試穿的產品圖片。支援下列值：- 以 `bytesBase64` 編碼的字串，用於編碼圖片。- `gcsUri` 字串 URI，指向 Google Cloud Storage 值區位置。
`maskImage` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#Image`)`` 選填。與這項產品相關聯的遮罩圖片。如果有提供，遮罩圖片會用來引導圖片編輯。
`productImageConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#ProductImageConfig`)`` 產品圖片的設定。

| JSON 表示法 |
|---|
| ``` { "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#Image`) }, "maskImage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#Image`) }, "productImageConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#ProductImageConfig`) } } ``` |

## Image

表示虛擬試穿的輸入圖片與中繼資料。
欄位 `mimeType` `string` 圖片的 MIME 類型。支援下列值：- image/jpeg - image/png
`data` `Union type` 虛擬試穿的圖片內容。支援下列值：- 以 `bytesBase64` 編碼的字串，用於編碼圖片。- `gcsUri` 字串 URI，指向 Google Cloud Storage 值區位置。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`bytesBase64Encoded` `string` 圖片經 base64 編碼的位元組。
`gcsUri` `string` 圖片的 Google Cloud Storage URI。URI 必須採用 `gs://` 格式。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, // data "bytesBase64Encoded": string, "gcsUri": string // Union type } ``` |

## ProductImageConfig

產品圖片的設定。
欄位 `maskMode` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MaskMode`)`` 用於控制分割邏輯的模式。
`dilation` `number` 選填。擴張遮罩的係數。有效值介於 \[0.0, 1.0\]。如果未設定，dilation 預設為 `0`。
`productDescription` `string` 選填。產品的文字描述。

| JSON 表示法 |
|---|
| ``` { "maskMode": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MaskMode`), "dilation": number, "productDescription": string } ``` |

## PersonImage

人物的圖片。模型會根據提供的人物圖片，產生該人物穿著 `productImages` 中服裝的虛擬試穿圖片。
欄位 `image` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#Image`)`` 必填。要試穿服裝產品的人物圖片。支援下列值：- 以 `bytesBase64` 編碼的字串，用於編碼圖片。- `gcsUri` 字串 URI，指向 Google Cloud Storage 值區位置。

| JSON 表示法 |
|---|
| ``` { "image": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance#Image`) } } ``` |