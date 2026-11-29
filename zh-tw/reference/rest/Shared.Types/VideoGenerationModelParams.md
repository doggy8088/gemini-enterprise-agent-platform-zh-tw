---
title: "VideoGenerationModelParams"
original_title: "VideoGenerationModelParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelParams"
lastmod: "2026-06-09T17:56:26+00:00"
---

# VideoGenerationModelParams

欄位 `sampleCount` `integer` 要產生的影片數量。如果未指定，則產生 1 部影片。
`storageUri` `string` 用於儲存產生影片的 Google Cloud Storage URI。URI 必須以 `gs://` 開頭，並指向值區或資料夾。如果指定此欄位，產生的影片會上傳至指定位置。
`fps` `integer` 產生影片的影格率，以每秒影格數 (fps) 表示。這個值可能會影響影片中動作的流暢度。如果未指定，則使用適合模型的預設值。
`durationSeconds` `number` 產生影片的目標長度，以秒為單位。產生影片的實際長度可能略有差異。如果未指定，則使用適合模型的預設值。
`seed` `integer` 隨機數字產生的種子。使用相同的種子與相同的輸入參數，會產生一致的影片產生結果。如果未指定，則使用隨機種子，每次會產生不同的影片。如果 `sampleCount` 大於 1，即使提供 `seed`，每部產生的影片也會使用不同的隨機種子。
`aspectRatio` `string` 產生影片的長寬比。支援的值：\* `16:9`（橫向）\* `9:16`（直向）
`resolution` `string` 產生影片的解析度。支援的值：\* `720p` \* `1080p`
`personGeneration` `string` 根據年齡外觀，控制是否可以產生有人物的影片。支援的值：\* `dont_allow`：禁止產生有人物的影片。\* `allow_adult`：允許產生有人物看似成人的影片。\* `allowAll`：允許產生有各年齡層人物的影片。如果未指定，則使用 `allow_adult`。
`pubsubTopic` `string` 要發佈影片產生進度的 Cloud Pub/Sub 主題。如果指定此欄位，系統會向該主題發佈詳細說明影片產生進度的訊息。主題格式必須為 `projects/{project}/topics/{topic}`。
`negativePrompt` `string` 不應出現在產生影片中的內容。例如："low quality"、"ugly"、"deformed"。
`enablePromptRewriting
(deprecated)` `boolean`

> [!WARNING]
> This item is deprecated!

已淘汰：這個欄位已淘汰，沒有任何作用。請改用 `enhancePrompt`。
`enhancePrompt` `boolean` 是否要在產生影片前自動強化提示詞。如果為 true，提示詞會經過改善，以產生品質更高的影片。如果啟用提示詞強化，提供 `seed` 不保證能產生一致的結果。預設為 true。
`generateAudio` `boolean` 是否要隨影片一併產生音訊。如果為 true，系統會為影片產生音軌。預設為 true。
`compressionQuality` `string` 產生影片的壓縮品質。較低的品質可能會產生較小的檔案大小，較高的品質則可能產生外觀較佳的影片。支援的值：\* `optimized`：（預設值）針對品質與檔案大小進行最佳化。\* `lossless`：最高品質，檔案較大。
`task` `string` 要執行的任務。如果未指定，任務會根據其他輸入欄位推斷。支援的值：\* `textToVideo`：根據文字提示詞產生影片。\* `imageToVideo`：根據起始影格、選填的結束影格和文字提示詞產生影片。\* `referenceToVideo`：根據一到三張參考圖片、選填的參考音訊和文字提示詞產生影片。\* `edit`：根據遮罩和文字提示詞編輯影片。\* `extend`：根據文字提示詞延長影片。\* `upscale`：將影片放大至較高解析度。
`resizeMode` `string` 產生影片的調整大小模式。支援的值：\* `pad`：將影片填補至指定的長寬比。\* `crop`：將影片裁剪至指定的長寬比。如果未指定，則使用 `pad`。

| JSON 表示法 |
|---|
| ``` { "sampleCount": integer, "storageUri": string, "fps": integer, "durationSeconds": number, "seed": integer, "aspectRatio": string, "resolution": string, "personGeneration": string, "pubsubTopic": string, "negativePrompt": string, "enablePromptRewriting": boolean, "enhancePrompt": boolean, "generateAudio": boolean, "compressionQuality": string, "task": string, "resizeMode": string } ``` |