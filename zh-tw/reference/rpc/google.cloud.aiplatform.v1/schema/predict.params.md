---
title: "預測參數"
original_title: "Predict Params"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params"
lastmod: "2026-07-22T17:38:06+00:00"
---

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.ImageClassificationPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.ImageObjectDetectionPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.ImageSegmentationPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.OutputOptions` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.TextEmbeddingPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.VideoActionRecognitionPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.VideoClassificationPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.VideoGenerationModelParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.VideoObjectTrackingPredictionParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.VirtualTryOnModelParams` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.VisionEmbeddingModelParams` （訊息）

## ImageClassificationPredictionParams

圖片分類的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 模型僅會傳回信心分數至少達到此值的預測。預設值為 0.0 |
| `max_predictions` | `int32` 模型每個執行個體最多只會傳回這麼多個依信心分數排序的頂尖預測結果。如果這個數字非常大，模型可能會傳回較少的預測結果。預設值為 10。 |

## ImageObjectDetectionPredictionParams

影像物件偵測的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 模型僅會傳回信心分數至少達到此值的預測。預設值為 0.0 |
| `max_predictions` | `int32` 模型每個執行個體最多只會傳回這麼多個依信賴度分數排序居前的預測。請注意，傳回的預測數量也受中繼資料的 predictionsLimit 限制。預設值為 10。 |

## ImageSegmentationPredictionParams

影像分割的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 當模型預測影像像素的類別時，只會針對其信心程度至少達到此值的像素提供預測。所有其他像素都會被歸類為背景。預設值為 0.5。 |

## OutputOptions

輸出圖片的設定選項。

| Fields ||
|---|---|
| `mime_type` | `string` 輸出圖片的 MIME 類型。支援下列值：- `image/jpeg` - `image/png` 如未設定，預設為 `image/png`。 |
| `compression_quality` | `int32` 指定 JPEG 圖片的壓縮品質。可接受的值介於 \[0, 100\] 範圍內。如未設定，預設為 `75`。 |

## TextEmbeddingPredictionParams

文字嵌入的預測模型參數。文字嵌入是文字的數值表示法，可捕捉語義，用於語義搜尋、分類與叢集等任務。

| Fields ||
|---|---|
| `auto_truncate` | `bool` 選填。是否靜默截斷超過輸入 token 上限的輸入。預設會啟用此行為。如果將此選項設為 false，超過上限的輸入會導致 INVALID_ARGUMENT 錯誤。 |
| `output_dimensionality` | `int32` 用來降低輸出嵌入維度的參數。部分模型支援此功能，可降低儲存與運算成本。如果指定此參數，必須使用模型支援的值。如果模型不支援，或您指定了不支援的維度，請求會失敗並回傳 `INVALID_ARGUMENT` 錯誤。 |

## VideoActionRecognitionPredictionParams

影片動作辨識的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 模型僅會傳回信心分數至少達到此值的預測。預設值為 0.0 |
| `max_predictions` | `int32` 模型每個影片影格最多只會依信賴度分數傳回這麼多個排名靠前的預測結果。如果這個數字非常大，模型每個影格傳回的預測結果可能會較少。預設值為 50。 |

## VideoClassificationPredictionParams

影片分類的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 模型僅會傳回信心分數至少達到此值的預測。預設值為 0.0 |
| `max_predictions` | `int32` 模型每個執行個體最多只會依信心分數傳回這麼多筆排名靠前的預測。若此數字非常大，模型可能會傳回較少的預測。預設值為 10,000。 |
| `segment_classification` | `bool` 設為 true 可請求區段層級分類。Agent Platform 會針對使用者在輸入執行個體中指定的影片整個時間區段，傳回標籤及其信心分數。預設值為 true |
| `shot_classification` | `bool` 設為 true 可請求鏡頭層級分類。Agent Platform 會判斷使用者在輸入執行個體中指定的影片整個時間區段內，每個鏡頭的邊界。接著，Agent Platform 會針對每個偵測到的鏡頭，傳回標籤及其信心分數，以及鏡頭的開始與結束時間。警告：此分類類型未進行模型評估，其品質取決於訓練資料，且未提供任何指標來說明該品質。預設值為 false |
| `one_sec_interval_classification` | `bool` 設為 true 可請求以一秒為間隔對影片進行分類。Agent Platform 會針對使用者在輸入執行個體中指定的影片整個時間區段的每一秒，傳回標籤及其信心分數警告：此分類類型未進行模型評估，其品質取決於訓練資料，且未提供任何指標來說明該品質。預設值為 false |

## VideoGenerationModelParams

| Fields ||
|---|---|
| `sample_count` | `int32` 要產生的影片數量。如果未指定，則產生 1 部影片。 |
| `storage_uri` | `string` 用於儲存產生影片的 Google Cloud Storage URI。URI 必須以 `gs://` 開頭，並指向值區或資料夾。如果指定此欄位，產生的影片會上傳至指定位置。 |
| `fps` | `int32` 產生影片的影格率，以每秒影格數 (fps) 表示。這個值可能會影響影片中動作的流暢度。如果未指定，則使用適合模型的預設值。 |
| `duration_seconds` | `double` 產生影片的目標長度，以秒為單位。產生影片的實際長度可能略有差異。如果未指定，則使用適合模型的預設值。 |
| `seed` | `int32` 隨機數字產生的種子。使用相同的種子與相同的輸入參數，會產生一致的影片產生結果。如果未指定，則使用隨機種子，每次會產生不同的影片。如果 `sample_count` 大於 1，即使提供 `seed`，每部產生的影片也會使用不同的隨機種子。 |
| `aspect_ratio` | `string` 產生影片的長寬比。支援的值：\* `16:9`（橫向）\* `9:16`（直向） |
| `resolution` | `string` 產生影片的解析度。支援的值：\* `720p` \* `1080p` |
| `person_generation` | `string` 根據年齡外觀，控制是否可以產生有人物的影片。支援的值：\* `dont_allow`：禁止產生有人物的影片。\* `allow_adult`：允許產生有人物看似成人的影片。\* `allow_all`：允許產生有各年齡層人物的影片。如果未指定，則使用 `allow_adult`。 |
| `pubsub_topic` | `string` 要發佈影片產生進度的 Cloud Pub/Sub 主題。如果指定此欄位，系統會向該主題發佈詳細說明影片產生進度的訊息。主題格式必須為 `projects/{project}/topics/{topic}`。 |
| `negative_prompt` | `string` 不應出現在產生影片中的內容。例如："low quality"、"ugly"、"deformed"。 |
| `enable_prompt_rewriting (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！淘汰聲明：此欄位已淘汰，且沒有效果。請改用 `enhance_prompt`。 |
| `enhance_prompt` | `bool` 是否要在產生影片前自動強化提示詞。如果為 true，提示詞會經過改善，以產生品質更高的影片。如果啟用提示詞強化，提供 `seed` 不保證能產生一致的結果。預設為 true。 |
| `generate_audio` | `bool` 是否要隨影片一併產生音訊。如果為 true，系統會為影片產生音軌。預設為 true。 |
| `compression_quality` | `string` 產生影片的壓縮品質。較低的品質可能會產生較小的檔案大小，較高的品質則可能產生外觀較佳的影片。支援的值：\* `optimized`：（預設值）針對品質與檔案大小進行最佳化。\* `lossless`：最高品質，檔案較大。 |
| `task` | `string` 要執行的任務。如果未指定，任務會根據其他輸入欄位推斷。支援的值：\* `text_to_video`：根據文字提示詞產生影片。\* `image_to_video`：根據起始影格、選填的結束影格和文字提示詞產生影片。\* `reference_to_video`：根據一到三張參考圖片、選填的參考音訊和文字提示詞產生影片。\* `edit`：根據遮罩和文字提示詞編輯影片。\* `extend`：根據文字提示詞延長影片。\* `upscale`：將影片放大至較高解析度。 |
| `resize_mode` | `string` 產生影片的調整大小模式。支援的值：\* `pad`：將影片填補至指定的長寬比。\* `crop`：將影片裁剪至指定的長寬比。如果未指定，則使用 `pad`。 |

## VideoObjectTrackingPredictionParams

影片物件追蹤的預測模型參數。

| Fields ||
|---|---|
| `confidence_threshold` | `float` 模型僅會傳回信心分數至少達到此值的預測。預設值為 0.0 |
| `max_predictions` | `int32` 模型每個影片影格最多只會依信賴度分數傳回這麼多個排名靠前的預測結果。如果這個數字非常大，模型每個影格傳回的預測結果可能會較少。預設值為 50。 |
| `min_bounding_box_size` | `float` 僅傳回最短邊長度至少達到此值（以影片影格大小的相對值表示）的邊界框。預設值為 0.0。 |

## VirtualTryOnModelParams

表示 Virtual Try-On 預測請求的參數。

| Fields ||
|---|---|
| `output_options` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.OutputOptions` 設定輸出圖片格式的選項。 |
| `sample_count` | `int32` 要產生的圖片數量。可接受的值介於 \[1,4\] 範圍內。如未設定，預設為 `1`。 |
| `storage_uri` | `string` 儲存產生圖片的 Google Cloud Storage 位置。 |
| `seed` | `int32` 圖片產生的隨機種子。這可以避免產生輸出圖片時的隨機性。如果提供了 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.VirtualTryOnModelParams.FIELDS.int32.google.cloud.aiplatform.v1.schema.predict.params.VirtualTryOnModelParams.seed` 值，必須將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.params#google.cloud.aiplatform.v1.schema.predict.params.VirtualTryOnModelParams.FIELDS.bool.google.cloud.aiplatform.v1.schema.predict.params.VirtualTryOnModelParams.add_watermark` 設為 `false`。 |
| `base_steps` | `int32` 要執行的擴散步驟數。步驟數越多，產生圖片的品質越高，但延遲也越大。如未設定，預設為 `32`。 |
| `safety_setting` | `string` 產生圖片的安全篩選等級。篩選器會封鎖含有令人反感內容的圖片。支援下列值：- `block-low-and-above`：最強的篩選等級，封鎖最為嚴格。- `block-medium-and-above`：封鎖部分有問題的內容提示詞與回應。- `block-only-high`：減少因安全性篩選器遭到封鎖的請求數量。可能會增加產生圖片中令人反感的內容。- `block-none`：只封鎖極少數有問題的提示詞與回應。此功能的存取受到限制。如未設定，預設為 `block_medium_and_above`。 |
| `person_generation` | `string` 控制產生的圖片中是否包含臉孔或人物。支援下列值：- `dont-allow`：不允許在產生的圖片中加入臉孔或人物。- `allow-adult`：僅允許產生成年人。- `allow-all`：允許產生所有年齡的人物。如未設定，預設為 `allow-adult`。 |
| `add_watermark` | `bool` 是否要在產生的圖片中加入浮水印。如未設定，預設為 `true`。 |
| `enhance_prompt` | `bool` 是否要在內部為支援此功能的模型加強使用者提供的提示詞。如未設定，預設為 `true`。 |

## VisionEmbeddingModelParams

此類型沒有欄位。
大型視覺模型嵌入 API 的參數格式。