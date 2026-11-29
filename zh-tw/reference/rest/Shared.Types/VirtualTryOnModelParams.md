---
title: "VirtualTryOnModelParams"
original_title: "VirtualTryOnModelParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelParams"
lastmod: "2026-07-22T17:38:06+00:00"
---

表示 Virtual Try-On 預測請求的參數。
欄位 `outputOptions` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/OutputOptions`)`` 設定輸出圖片格式的選項。
`sampleCount` `integer` 要產生的圖片數量。接受的值介於 \[1,4\] 範圍內。

如果未設定，預設為 `1`。
`storageUri` `string` 儲存產生圖片的 Google Cloud Storage 位置。
`seed` `integer` 圖片產生的隨機種子。這可以避免產生輸出圖片時的隨機性。

如果提供了 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelParams#FIELDS.seed` 值，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelParams#FIELDS.add_watermark` 必須設為 `false`。
`baseSteps` `integer` 要執行的擴散步驟數。步驟數越多，產生圖片的品質越高，但延遲也越大。

如果未設定，預設為 `32`。
`safetySetting` `string` 產生圖片的安全篩選等級。篩選器會封鎖含有令人反感內容的圖片。

支援下列值：

- `block-low-and-above`：最強的篩選等級，封鎖最為嚴格。
- `block-medium-and-above`：封鎖部分有問題的內容提示詞與回應。
- `block-only-high`：減少因安全篩選而遭到封鎖的請求數量。可能會增加產生圖片中令人反感的內容。
- `block-none`：只封鎖極少數有問題的提示詞與回應。此功能的存取受到限制。

如果未設定，預設為 `block_medium_and_above`。
`personGeneration` `string` 控制產生的圖片中是否包含臉孔或人物。

支援下列值：

- `dont-allow`：不允許在產生的圖片中包含臉孔或人物。
- `allow-adult`：僅允許產生成年人。
- `allow-all`：允許產生所有年齡層的人物。

如果未設定，預設為 `allow-adult`。
`addWatermark` `boolean` 是否要在產生的圖片中加入浮水印。

如果未設定，預設為 `true`。
`enhancePrompt` `boolean` 是否要在內部為支援此功能的模型加強使用者提供的提示詞。

如果未設定，預設為 `true`。

| JSON 表示法 |
|---|
| ``` { "outputOptions": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/OutputOptions`) }, "sampleCount": integer, "storageUri": string, "seed": integer, "baseSteps": integer, "safetySetting": string, "personGeneration": string, "addWatermark": boolean, "enhancePrompt": boolean } ``` |