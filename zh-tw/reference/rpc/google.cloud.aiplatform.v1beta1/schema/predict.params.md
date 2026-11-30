---
title: "預測參數"
original_title: "Predict Params"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params"
lastmod: "2026-07-22T17:38:06+00:00"
---

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.ImageClassificationPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.ImageObjectDetectionPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.ImageSegmentationPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.OutputOptions` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.TextEmbeddingPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.VideoActionRecognitionPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.VideoClassificationPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.VideoGenerationModelParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.VideoObjectTrackingPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.VirtualTryOnModelParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.VisionEmbeddingModelParams` （訊息）

## ImageClassificationPredictionParams

圖片分類的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 模型只會傳回信心分數至少達到此值的預測結果。預設值為 0.0 |
| `max_predictions` | `int32` 模型每個執行個體最多只會傳回這麼多個依信心分數排序在前的預測結果。如果此數字非常大，模型傳回的預測結果可能會較少。預設值為 10。 |

## ImageObjectDetectionPredictionParams

圖片物件偵測的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 模型只會傳回信心分數至少達到此值的預測結果。預設值為 0.0 |
| `max_predictions` | `int32` 模型每個執行個體最多只會傳回這麼多個依信心分數排序在前的預測結果。請注意，傳回的預測結果數量也會受到中繼資料 predictionsLimit 的限制。預設值為 10。 |

## ImageSegmentationPredictionParams

圖片分割的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 當模型預測圖片像素的類別時，只會針對其信心至少達到此程度的像素提供預測結果。所有其他像素都會歸類為背景。預設值為 0.5。 |

## OutputOptions

輸出圖片的設定選項。

| Fields ||
|---|---|
| `mime_type` | `string` 輸出圖片的 MIME 類型。支援下列值：- `image/jpeg` - `image/png` 如果未設定，預設為 `image/png`。 |
| `compression_quality` | `int32` 指定 JPEG 圖片的壓縮品質。可接受的值介於 \[0, 100\] 之間。如果未設定，預設為 `75`。 |

## TextEmbeddingPredictionParams

文字嵌入的預測模型參數。文字嵌入是文字的數值表示法，可捕捉語意，適用於語意搜尋、分類與叢集等工作。

| Fields ||
|---|---|
| `auto_truncate` | `bool` 選填。是否以無訊息方式截斷超過輸入 token 上限的輸入內容。此行為預設為啟用。如果將此選項設為 false，超過上限的輸入內容會導致 INVALID_ARGUMENT 錯誤。 |
| `output_dimensionality` | `int32` 用於降低輸出嵌入維度的參數。部分模型支援此特徵，可降低儲存與運算成本。如果指定此參數，必須使用模型支援的值。如果模型不支援此參數，或指定了不支援的維度，請求會失敗並傳回 `INVALID_ARGUMENT` 錯誤。 |

## VideoActionRecognitionPredictionParams

影片動作辨識的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 模型只會傳回信心分數至少達到此值的預測結果。預設值為 0.0 |
| `max_predictions` | `int32` 模型每個影片影格最多只會傳回這麼多個依信心分數排序在前的預測結果。如果此數字非常大，模型每個影格傳回的預測結果可能會較少。預設值為 50。 |

## VideoClassificationPredictionParams

影片分類的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 模型只會傳回信心分數至少達到此值的預測結果。預設值為 0.0 |
| `max_predictions` | `int32` 模型每個執行個體最多只會傳回這麼多個依信心分數排序在前的預測結果。如果此數字非常大，模型傳回的預測結果可能會較少。預設值為 10,000。 |
| `segment_classification` | `bool` 設為 true 可請求片段層級分類。Agent Platform 會針對使用者在輸入執行個體中指定的影片整個時間片段，傳回標籤及其信心分數。預設值為 true |
| `shot_classification` | `bool` 設為 true 可請求鏡頭層級分類。Agent Platform 會判斷使用者在輸入執行個體中指定的影片整個時間片段內，每個攝影機鏡頭的邊界。接著，Agent Platform 會針對每個偵測到的鏡頭，傳回標籤及其信心分數，以及該鏡頭的開始與結束時間。警告：此分類類型不會進行模型評估，其品質取決於訓練資料，且未提供任何指標來描述該品質。預設值為 false |
| `one_sec_interval_classification` | `bool` 設為 true 可請求以一秒為間隔對影片進行分類。Agent Platform 會針對使用者在輸入內容中指定的影片整個時間片段的每一秒，傳回標籤及其信心分數。警告：此分類類型不會進行模型評估，其品質取決於訓練資料，且未提供任何指標來描述該品質。預設值為 false |

## VideoGenerationModelParams

| Fields ||
|---|---|
| `sample_count` | `int32` 要生成的影片數量。如果未指定，則生成 1 部影片。 |
| `storage_uri` | `string` 用於儲存生成影片的 Google Cloud Storage URI。URI 必須以 `gs://` 開頭，並指向值區或資料夾。如果指定此欄位，生成的影片會上傳至指定位置。 |
| `fps` | `int32` 生成影片的影格率，單位為每秒影格數 (fps)。此值會影響影片中動作的流暢度。如果未指定，系統會使用適合該模型的預設值。 |
| `duration_seconds` | `double` 生成影片的目標長度，單位為秒。生成影片的實際長度可能會略有差異。如果未指定，系統會使用適合該模型的預設值。 |
| `seed` | `int32` 隨機數字生成的種子。使用相同的種子搭配相同的輸入參數，會產生一致的影片生成結果。如果未指定，系統會使用隨機種子，每次生成的影片都會不同。如果 `sample_count` 大於 1，即使提供了 `seed`，每部生成的影片仍會使用不同的隨機種子。 |
| `aspect_ratio` | `string` 生成影片的長寬比。支援的值：\* `16:9`（橫向）\* `9:16`（直向） |
| `resolution` | `string` 生成影片的解析度。支援的值：\* `720p` \* `1080p` |
| `person_generation` | `string` 根據外觀年齡，控制是否可以生成包含人物的影片。支援的值：\* `dont_allow`：禁止生成包含人物的影片。\* `allow_adult`：允許生成包含外觀為成人的影片。\* `allow_all`：允許生成包含各年齡層人物的影片。如果未指定，則使用 `allow_adult`。 |
| `pubsub_topic` | `string` 用於發布影片生成進度的 Cloud Pub/Sub 主題。如果指定此欄位，系統會將詳述影片生成進度的訊息發布至該主題。主題格式必須為 `projects/{project}/topics/{topic}`。 |
| `negative_prompt` | `string` 不應出現在生成影片中的內容。例如："low quality"、"ugly"、"deformed"。 |
| `enable_prompt_rewriting (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 已淘汰：此欄位已淘汰，不具任何作用。請改用 `enhance_prompt`。 |
| `enhance_prompt` | `bool` 是否在生成影片前自動加強提示詞。如果為 true，系統會改善提示詞以生成品質更高的影片。如果已啟用提示詞加強功能，提供 `seed` 不保證能產生一致的結果。預設為 true。 |
| `generate_audio` | `bool` 是否隨影片一併生成音訊。如果為 true，系統會為影片生成音軌。預設為 true。 |
| `compression_quality` | `string` 生成影片的壓縮品質。品質較低可能會使檔案較小，品質較高則可能使影片外觀較佳。支援的值：\* `optimized`：（預設值）針對品質與檔案大小進行最佳化。\* `lossless`：最高品質，檔案較大。 |
| `task` | `string` 要執行的任務。如果未指定，系統會根據其他輸入欄位推斷任務。支援的值：\* `text_to_video`：根據文字提示詞生成影片。\* `image_to_video`：根據起始影格、選填的結束影格及文字提示詞生成影片。\* `reference_to_video`：根據一至三張參考圖片、選填的參考音訊及文字提示詞生成影片。\* `edit`：根據遮罩與文字提示詞編輯影片。\* `extend`：根據文字提示詞延長影片。\* `upscale`：將影片放大至較高解析度。 |
| `resize_mode` | `string` 生成影片的調整大小模式。支援的值：\* `pad`：將影片填補至指定的長寬比。\* `crop`：將影片裁剪至指定的長寬比。如果未指定，則使用 `pad`。 |

## VideoObjectTrackingPredictionParams

影片物件追蹤的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 模型只會傳回信心分數至少達到此值的預測結果。預設值為 0.0 |
| `max_predictions` | `int32` 模型每個影片影格最多只會傳回這麼多個依信心分數排序在前的預測結果。如果此數字非常大，模型每個影格傳回的預測結果可能會較少。預設值為 50。 |
| `min_bounding_box_size` | `float` 只會傳回最短邊至少達到此長度（以影片影格大小的相對值表示）的邊界框。預設值為 0.0。 |

## VirtualTryOnModelParams

代表虛擬試穿預測請求的參數。

| Fields ||
|---|---|
| `output_options` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.OutputOptions` 設定輸出圖片格式的選項。 |
| `sample_count` | `int32` 要生成的圖片數量。可接受的值介於 \[1,4\] 之間。如果未設定，預設為 `1`。 |
| `storage_uri` | `string` 儲存生成圖片的 Google Cloud Storage 位置。 |
| `seed` | `int32` 圖片生成的隨機種子。此種子可避免生成輸出圖片時的隨機性。如果已提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.VirtualTryOnModelParams.FIELDS.int32.google.cloud.aiplatform.v1beta1.schema.predict.params.VirtualTryOnModelParams.seed` 值，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.params#google.cloud.aiplatform.v1beta1.schema.predict.params.VirtualTryOnModelParams.FIELDS.bool.google.cloud.aiplatform.v1beta1.schema.predict.params.VirtualTryOnModelParams.add_watermark` 必須設為 `false`。 |
| `base_steps` | `int32` 要執行的擴散步驟數。步驟數越高，生成圖片的品質越高，但延遲也越大。如果未設定，預設為 `32`。 |
| `safety_setting` | `string` 生成圖片的安全篩選等級。此篩選器會封鎖含有令人反感內容的圖片。支援下列值：- `block-low-and-above`：最強的篩選等級，封鎖最為嚴格。- `block-medium-and-above`：封鎖部分有問題的內容提示詞與回應。- `block-only-high`：減少因安全篩選器而遭封鎖的請求數量。可能會增加生成圖片中令人反感的內容。- `block-none`：僅封鎖極少數有問題的提示詞與回應。此功能的使用權限受到限制。如果未設定，預設為 `block_medium_and_above`。 |
| `person_generation` | `string` 控制生成圖片中是否包含臉部或人物。支援下列值：- `dont-allow`：禁止在生成圖片中加入臉部或人物。- `allow-adult`：僅允許生成成人。- `allow-all`：允許生成各年齡層的人物。如果未設定，預設為 `allow-adult`。 |
| `add_watermark` | `bool` 是否在生成圖片中加入浮水印。如果未設定，預設為 `true`。 |
| `enhance_prompt` | `bool` 是否針對支援此功能的模型，在內部加強使用者提供的提示詞。如果未設定，預設為 `true`。 |

## VisionEmbeddingModelParams

此類型沒有欄位。
大型視覺模型嵌入 API 的參數格式。