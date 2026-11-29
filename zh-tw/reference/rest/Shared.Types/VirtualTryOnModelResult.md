---
title: "VirtualTryOnModelResult"
original_title: "VirtualTryOnModelResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelResult"
lastmod: "2026-09-01T18:06:28+00:00"
---

表示 Virtual Try-On 預測的輸出。
欄位 `images[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelResult#Image`)`` 產生的圖片清單。傳回的圖片數量等於請求中提供的 `sampleCount` 參數。

| JSON 表示法 |
|---|
| ``` { "images": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelResult#Image`) } ] } ``` |

## Image

包含產生的圖片，或說明圖片遭到篩除原因的資訊。
欄位 `mimeType` `string` 產生圖片的 MIME 類型。

支援的值如下：\* `image/png` \* `image/jpeg`
`data` `Union type` 產生的圖片資料或篩選原因。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`bytesBase64Encoded` `string` 產生的圖片，以 base64 編碼的位元組字串表示。
`gcsUri` `string` 儲存產生圖片的 Google Cloud Storage URI。
`raiFilteredReason` `string` 產生圖片遭到 Responsible AI 檢查篩除的原因。如果這個欄位存在，就不會傳回圖片。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, // data "bytesBase64Encoded": string, "gcsUri": string, "raiFilteredReason": string // Union type } ``` |