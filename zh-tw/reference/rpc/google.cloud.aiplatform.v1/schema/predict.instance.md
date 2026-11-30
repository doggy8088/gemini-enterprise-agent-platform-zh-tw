---
title: "預測執行個體"
original_title: "Predict Instance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance"
lastmod: "2026-07-22T17:38:06+00:00"
---

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.ImageClassificationPredictionInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.ImageObjectDetectionPredictionInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.ImageSegmentationPredictionInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.TextClassificationPredictionInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.TextEmbeddingPredictionInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.TextEmbeddingPredictionInstance.TaskType` （列舉）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.TextExtractionPredictionInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.TextSentimentPredictionInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoActionRecognitionPredictionInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoClassificationPredictionInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance.Image` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance.Mask` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance.ReferenceImage` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance.Video` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoObjectTrackingPredictionInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.Image` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.PersonImage` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImageConfig` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImageConfig.MaskMode` （列舉）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VisionEmbeddingModelInstance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VisionEmbeddingModelInstance.Image` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VisionEmbeddingModelInstance.Video` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VisionEmbeddingModelInstance.Video.VideoSegmentConfig` （訊息）

## ImageClassificationPredictionInstance

圖片分類的預測輸入格式。

| Fields ||
|---|---|
| `content` | `string` 要據以進行預測的圖片位元組或 Cloud Storage URI。 |
| `mime_type` | `string` 圖片內容的 MIME 類型。僅支援下列 MIME 類型的圖片。- image/jpeg - image/gif - image/png - image/webp - image/bmp - image/tiff - image/vnd.microsoft.icon |

## ImageObjectDetectionPredictionInstance

影像物件偵測的預測輸入格式。

| Fields ||
|---|---|
| `content` | `string` 要據以進行預測的圖片位元組或 Cloud Storage URI。 |
| `mime_type` | `string` 圖片內容的 MIME 類型。僅支援下列 MIME 類型的圖片。- image/jpeg - image/gif - image/png - image/webp - image/bmp - image/tiff - image/vnd.microsoft.icon |

## ImageSegmentationPredictionInstance

影像分割的預測輸入格式。

| Fields ||
|---|---|
| `content` | `string` 用來進行預測的影像位元組。 |
| `mime_type` | `string` 影像內容的 MIME 類型。僅支援下列 MIME 類型的影像。- image/jpeg - image/png |

## TextClassificationPredictionInstance

文字分類的預測輸入格式。

| Fields ||
|---|---|
| `content` | `string` 要據以進行預測的文字片段。 |
| `mime_type` | `string` 文字片段的 MIME 類型。支援的 MIME 類型列於下方。- text/plain |

## TextEmbeddingPredictionInstance

文字嵌入的預測輸入格式。嵌入是文字的數值表示法（浮點數向量），可捕捉文字的語義，讓語義搜尋、分類與叢集等任務得以實現。LINT.IfChange

| Fields ||
|---|---|
| `content` | `string` 要產生嵌入的文字段落，可以是片語、句子或文件。 |
| `title` | `string` `content` 欄位中文字段落的標題。如果您要為 `RETRIEVAL_DOCUMENT` 任務類型嵌入文件，提供標題可以提升嵌入的品質。 |
| `task_type` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.TextEmbeddingPredictionInstance.TaskType` 產生出的嵌入將用於的任務。模型會利用這項提示，產生針對您的使用情境最佳化的嵌入。如果未設定，則使用預設任務類型。 |

## TaskType

代表嵌入向量將用於的下游工作。指定工作類型有助於模型產生針對您的使用案例最佳化的嵌入向量。未來可能會新增工作類型。

| Enums ||
|---|---|
| `DEFAULT` | 未指定工作類型。模型將使用適合語意相似度與檢索的預設值。 |
| `RETRIEVAL_QUERY` | 指定所給文字是搜尋／檢索情境中的查詢。請對將用於搜尋文件語料庫的嵌入向量使用此工作類型。 |
| `RETRIEVAL_DOCUMENT` | 指定所給文字是正在搜尋的語料庫中的文件。請對屬於將被搜尋的語料庫的文字使用此工作類型。 |
| `SEMANTIC_SIMILARITY` | 請對語意文字相似度 (STS) 使用此工作類型。這些嵌入向量將彼此比較，以衡量語意相似度。 |
| `CLASSIFICATION` | 指定所給文字將被分類。請使用此工作類型產生嵌入向量，作為分類模型的輸入（例如，將文字分類為垃圾訊息或非垃圾訊息）。 |
| `CLUSTERING` | 指定嵌入向量將用於叢集。請使用此工作類型產生嵌入向量，以將相似的文字分組在一起。 |
| `QUESTION_ANSWERING` | 指定嵌入向量將用於問答。請使用此工作類型為屬於問答系統的文字產生嵌入向量。 |
| `FACT_VERIFICATION` | 指定嵌入向量將用於事實查核。請使用此工作類型為屬於事實查核系統的文字產生嵌入向量。 |
| `CODE_RETRIEVAL_QUERY` | 指定嵌入向量將用於程式碼檢索。請使用此工作類型為將用於搜尋程式碼語料庫的嵌入向量。 |

## TextExtractionPredictionInstance

文字擷取的預測輸入格式。

| Fields ||
|---|---|
| `content` | `string` 要據以進行預測的文字片段。 |
| `mime_type` | `string` 文字片段的 MIME 類型。支援的 MIME 類型列於下方。- text/plain |
| `key` | `string` 此欄位僅用於批次預測。若提供 key，批次預測結果將對應至此 key。若省略，批次預測結果將包含整個輸入執行個體。Agent Platform 不會檢查請求中的 key 是否重複，因此呼叫端須自行確保 key 唯一。 |

## TextSentimentPredictionInstance

文字情感的預測輸入格式。

| Fields ||
|---|---|
| `content` | `string` 要據以進行預測的文字片段。 |
| `mime_type` | `string` 文字片段的 MIME 類型。支援的 MIME 類型列於下方。- text/plain |

## VideoActionRecognitionPredictionInstance

影片動作辨識的預測輸入格式。

| Fields ||
|---|---|
| `content` | `string` 要執行預測的影片所在的 Google Cloud Storage 位置。 |
| `mime_type` | `string` 影片內容的 MIME 類型。僅支援以下類型：video/mp4 video/avi video/quicktime |
| `time_segment_start` | `string` 要執行預測的影片時間區段的開始時間（含）。以自影片開頭起算的秒數表示，並在結尾加上 "s"。小數部分可精確至微秒。 |
| `time_segment_end` | `string` 要執行預測的影片時間區段的結束時間（不含）。以自影片開頭起算的秒數表示，並在結尾加上 "s"。小數部分可精確至微秒，也允許使用 "inf" 或 "Infinity"，表示影片結尾。 |

## VideoClassificationPredictionInstance

影片分類的預測輸入格式。

| Fields ||
|---|---|
| `content` | `string` 要執行預測的影片所在的 Google Cloud Storage 位置。 |
| `mime_type` | `string` 影片內容的 MIME 類型。僅支援以下類型：video/mp4 video/avi video/quicktime |
| `time_segment_start` | `string` 要執行預測的影片時間區段的開始時間（含）。以自影片開頭起算的秒數表示，並在結尾加上 "s"。小數部分可精確至微秒。 |
| `time_segment_end` | `string` 要執行預測的影片時間區段的結束時間（不含）。以自影片開頭起算的秒數表示，並在結尾加上 "s"。小數部分可精確至微秒，也允許使用 "inf" 或 "Infinity"，表示影片結尾。 |

## VideoGenerationModelInstance

影片產生預測請求的執行個體。

| Fields ||
|---|---|
| `prompt` | `string` 要產生的影片的文字說明。提示詞應指定主題、風格，以及應出現在影片中的任何特定元素或動作。 |
| `image` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance.Image` 選填圖片，用於影片產生的起點，作為產生影片的第一個影格。如果提供 `image`，就無法使用 `video` 和 `reference_images`。 |
| `video` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance.Video` 選填輸入影片，用於影片產生的起點。如果提供 `video`，就無法使用 `image` 和 `reference_images`。如果同時提供 `mask`，輸入影片會根據遮罩進行編輯。如果未提供 `mask`，輸入影片會延長長度。 |
| `last_frame` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance.Image` 用於產生影片最後一個影格的圖片。只有同時提供 `image` 時，才能使用這個欄位。 |
| `camera_control` | `string` 要套用至產生影片的攝影機動作。只有同時提供 `image` 時，才能使用這個欄位。支援的值：- `fixed`：無攝影機動作。- `pan_left`：將攝影機向左平移。- `pan_right`：將攝影機向右平移。- `tilt_up`：將攝影機向上傾斜。- `tilt_down`：將攝影機向下傾斜。- `truck_left`：將攝影機向左橫移。- `truck_right`：將攝影機向右橫移。- `pedestal_up`：將攝影機向上升。- `pedestal_down`：將攝影機向下降低。- `push_in`：將攝影機推近主體。- `pull_out`：將攝影機拉離主體。 |
| `mask` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance.Mask` 選填遮罩，要套用至輸入 `video`，適用於插入或移除物件或外擴等影片編輯工作。 |
| `reference_images[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance.ReferenceImage` 選填的參考圖片，用於引導影片產生。如果提供 `reference_images`，也必須提供 `prompt`，且無法使用 `image`、`video` 和 `last_frame`。最多可以提供 3 張 `asset` 圖片或 1 張 `style` 圖片。 |

## Image

定義輸入圖片格式。

| Fields ||
|---|---|
| `mime_type` | `string` 圖片的 MIME 類型。支援的 MIME 類型：- image/jpeg - image/png |
| Union field `data`。圖片資料。圖片可以 base64 編碼的位元組或 Google Cloud Storage URI 的形式提供。`data` 只能是下列其中之一： ||
| `bytes_base64_encoded` | `string` 以 base64 編碼的圖片位元組。 |
| `gcs_uri` | `string` 指向圖片檔案的 Google Cloud Storage URI。 |

## Mask

定義用於影片編輯的輸入遮罩格式。遮罩會指定影片或圖片中要修改或保留的區域。

| Fields ||
|---|---|
| `mime_type` | `string` 遮罩的 MIME 類型。支援的 MIME 類型：- image/png - image/jpeg - image/webp - video/mov - video/mpeg - video/mp4 - video/mpg - video/avi - video/wmv - video/mpegps - video/flv |
| `mask_mode` | `string` 指定遮罩套用至輸入影片進行編輯的方式。對於 `insert`、`remove` 和 `remove_static` 模式，遮罩必須與輸入影片具有相同的長寬比。對於 `outpaint` 模式，遮罩可以是 9:16 或 16:9。支援的值：- `insert`：遮罩會定義輸入影片第一個影格中的矩形區域。`prompt` 中描述的物件會插入此區域，並出現在後續影格中。- `remove`：遮罩會識別第一個影格中要追蹤並從影片中移除的物件。- `remove_static`：遮罩會識別影片中的靜態區域，從該區域移除物件。- `outpaint`：遮罩會定義放置輸入影片的區域。此區域以外的範圍會根據 `prompt` 產生。外擴不支援影片遮罩。 |
| Union field `data`。遮罩資料。遮罩可以 base64 編碼的位元組或 Google Cloud Storage URI 的形式提供。`data` 只能是下列其中之一： ||
| `bytes_base64_encoded` | `string` 以 base64 編碼的遮罩位元組。 |
| `gcs_uri` | `string` 指向遮罩檔案的 Google Cloud Storage URI。 |

## ReferenceImage

定義輸入參考圖片格式。參考圖片可提供額外背景資訊來引導影片產生，例如風格或素材。

| Fields ||
|---|---|
| `image` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VideoGenerationModelInstance.Image` 參考圖片的圖片資料。 |
| `reference_type` | `string` 參考圖片的類型，定義其如何影響影片產生。支援的值：- `asset`：參考圖片會為產生的影片提供素材，例如場景、物件或角色。- `style`：參考圖片的美學特質（例如顏色、光線、質地）會用來定義產生影片的風格，例如 'anime'、'photography' 或 'origami'。 |

## Video

定義輸入影片格式。

| Fields ||
|---|---|
| `mime_type` | `string` 影片的 MIME 類型。支援的 MIME 類型：- video/mov - video/mpeg - video/mp4 - video/mpg - video/avi - video/wmv - video/mpegps - video/flv |
| Union field `data`。影片資料。影片可以 base64 編碼的位元組或 Google Cloud Storage URI 的形式提供。`data` 只能是下列其中之一： ||
| `gcs_uri` | `string` 指向影片檔案的 Google Cloud Storage URI。 |
| `bytes_base64_encoded` | `string` 以 base64 編碼的影片位元組。 |

## VideoObjectTrackingPredictionInstance

影片物件追蹤的預測輸入格式。

| Fields ||
|---|---|
| `content` | `string` 要執行預測的影片所在的 Google Cloud Storage 位置。 |
| `mime_type` | `string` 影片內容的 MIME 類型。僅支援以下類型：video/mp4 video/avi video/quicktime |
| `time_segment_start` | `string` 要執行預測的影片時間區段的開始時間（含）。以自影片開頭起算的秒數表示，並在結尾加上 "s"。小數部分可精確至微秒。 |
| `time_segment_end` | `string` 要執行預測的影片時間區段的結束時間（不含）。以自影片開頭起算的秒數表示，並在結尾加上 "s"。小數部分可精確至微秒，也允許使用 "inf" 或 "Infinity"，表示影片結尾。 |

## VirtualTryOnModelInstance

虛擬試穿模型的媒體產生輸入格式。

| Fields ||
|---|---|
| `prompt` | `string` 描述所需圖片的文字提示詞。 |
| `product_images[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage` 必填。要讓人物試穿的單一產品圖片。 |
| `person_image` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.PersonImage` 要虛擬試穿服裝的人物圖片。 |

## Image

表示虛擬試穿的輸入圖片與中繼資料。

| Fields ||
|---|---|
| `mime_type` | `string` 圖片的 MIME 類型。支援下列值：- image/jpeg - image/png |
| Union field `data`。虛擬試穿的圖片內容。支援下列值：- 以 `bytesBase64` 編碼的字串，該字串會對圖片進行編碼。- `gcsUri` 字串 URI，指向 Google Cloud Storage bucket 位置。`data` 只能是下列其中之一： ||
| `bytes_base64_encoded` | `string` 圖片經 base64 編碼的位元組。 |
| `gcs_uri` | `string` 圖片的 Google Cloud Storage URI。URI 必須採用 `gs://` 格式。 |

## PersonImage

人物的圖片。模型會根據提供的人物圖片，產生該人物穿著 `product_images` 中服裝的虛擬試穿圖片。

| Fields ||
|---|---|
| `image` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.Image` 必填。要試穿服裝產品的人物圖片。支援下列值：- 以 `bytesBase64` 編碼的字串，用於編碼圖片。- `gcsUri` 字串 URI，指向 Google Cloud Storage 值區位置。 |

## ProductImage

ProductImage 用於提供產品圖片及其相關的 Virtual Try On 設定選項。

| Fields ||
|---|---|
| `image` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.Image` 必填。要讓人物虛擬試穿的產品圖片。支援下列值：- 以 `bytesBase64` 編碼的字串，用於編碼圖片。- `gcsUri` 字串 URI，指向 Google Cloud Storage 值區位置。 |
| `mask_image` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.Image` 選填。與這項產品相關聯的遮罩圖片。如果有提供，遮罩圖片會用來引導圖片編輯。 |
| `product_image_config` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImageConfig` 產品圖片的設定。 |

## ProductImageConfig

產品圖片的設定。

| Fields ||
|---|---|
| `mask_mode` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImageConfig.MaskMode` 用於控制分割邏輯的模式。 |
| `dilation` | `float` 選填。擴張遮罩的係數。有效值介於 \[0.0, 1.0\]。如果未設定，dilation 預設為 `0`。 |
| `product_description` | `string` 選填。產品的文字描述。 |

## MaskMode

若未提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage.FIELDS.google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.Image.google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage.mask_image`，則為產品圖片產生遮罩的模式。遮罩是一張圖片，用來指定要穿著的服裝區域。

| Enums ||
|---|---|
| `MASK_MODE_DEFAULT` | 若未指定，服務會使用預設的遮罩產生模式。 |
| `MASK_MODE_USER_PROVIDED` | 使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage.FIELDS.google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.Image.google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage.mask_image` 中提供的遮罩。不會執行遮罩產生。 |
| `MASK_MODE_DETECTION_BOX` | 根據 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage.FIELDS.google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.Image.google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage.image` 中偵測到的邊界框產生遮罩。 |
| `MASK_MODE_CLOTHING_AREA` | 透過分割 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage.FIELDS.google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.Image.google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage.image` 中的服裝區域來產生遮罩。 |
| `MASK_MODE_PARSED_PERSON` | 透過分割 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage.FIELDS.google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.Image.google.cloud.aiplatform.v1.schema.predict.instance.VirtualTryOnModelInstance.ProductImage.image` 中的人物與服裝來產生遮罩。 |

## VisionEmbeddingModelInstance

向視覺模型請求嵌入的輸入格式。嵌入是一串數字，代表文字、圖片或影片的語義。嵌入可用於許多應用，例如搜尋相似圖片或取得推薦內容。每個執行個體必須恰好指定 `text`、`image` 或 `video` 其中一個欄位。

| Fields ||
|---|---|
| `image` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VisionEmbeddingModelInstance.Image` 要產生嵌入的圖片。 |
| `text` | `string` 要產生嵌入的文字。 |
| `video` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VisionEmbeddingModelInstance.Video` 要產生嵌入的影片。 |

## Image

表示用於產生嵌入的圖片輸入。

| Fields ||
|---|---|
| `mime_type` | `string` 圖片的 MIME 類型。支援的 MIME 類型如下：- `image/jpeg` - `image/png` |
| Union field `data`。`data` 只能是下列其中之一： ||
| `bytes_base64_encoded` | `string` 圖片經 base64 編碼的位元組。 |
| `gcs_uri` | `string` 指向圖片檔案的 Cloud Storage URI。格式：`gs://bucket/object` |

## Video

表示用於產生嵌入的影片輸入。

| Fields ||
|---|---|
| `video_segment_config` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.instance#google.cloud.aiplatform.v1.schema.predict.instance.VisionEmbeddingModelInstance.Video.VideoSegmentConfig` 處理影片片段的設定。如果有指定，就會為該片段產生嵌入。如果未指定，則會為整部影片產生嵌入。 |
| Union field `data`。`data` 只能是下列其中之一： ||
| `bytes_base64_encoded` | `string` 影片經 base64 編碼的位元組。 |
| `gcs_uri` | `string` 指向影片檔案的 Cloud Storage URI。格式：`gs://bucket/object` |

## VideoSegmentConfig

處理影片片段的設定。

| Fields ||
|---|---|
| `start_offset_sec` | `int32` 影片片段的開始偏移量，以秒為單位。 |
| `end_offset_sec` | `int32` 影片片段的結束偏移量，以秒為單位。 |
| `interval_sec` | `int32` 要產生嵌入的影片間隔。`interval_sec` 的最小值為 4。如果間隔小於 4，會傳回 `InvalidArgumentError`。間隔的最大值沒有限制。不過，如果間隔大於 `min(video_length, 120s)`，可能會影響產生嵌入的品質。 |