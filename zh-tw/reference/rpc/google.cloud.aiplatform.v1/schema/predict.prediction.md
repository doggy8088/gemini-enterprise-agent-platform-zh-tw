---
title: "預測結果"
original_title: "Predict Prediction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction"
lastmod: "2026-07-22T17:38:06+00:00"
---

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.ClassificationPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.ImageObjectDetectionPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.ImageSegmentationPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TabularClassificationPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TabularRegressionPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TextEmbedding` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TextEmbedding.Statistics` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TextEmbeddingPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TextExtractionPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TextSentimentPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TftFeatureImportance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TimeSeriesForecastingPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VideoActionRecognitionPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VideoClassificationPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VideoGenerationModelResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VideoObjectTrackingPredictionResult` （訊息）
- `https:///frame/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VideoObjectTrackingPredictionResult.Frame` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VirtualTryOnModelResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VirtualTryOnModelResult.Image` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VisionEmbeddingModelResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VisionEmbeddingModelResult.VideoEmbedding` （訊息）

## ClassificationPredictionResult

圖片與文字分類的預測輸出格式。

| Fields ||
|---|---|
| `ids[]` | `int64` 已識別的 AnnotationSpec 的資源 ID。 |
| `display_names[]` | `string` 已識別之 AnnotationSpec 的顯示名稱，順序與 ID 一致。 |
| `confidences[]` | `float` 模型對預測 ID 正確性的信心值，數值越高表示信心越高。順序與 ID 相符。 |

## ImageObjectDetectionPredictionResult

影像物件偵測的預測輸出格式。

| Fields ||
|---|---|
| `ids[]` | `int64` 已識別之 AnnotationSpec 的資源 ID，依信賴度分數遞減排序。 |
| `display_names[]` | `string` 已識別之 AnnotationSpec 的顯示名稱，順序與 ID 一致。 |
| `confidences[]` | `float` 模型對預測 ID 正確性的信心值，數值越高表示信心越高。順序與 ID 相符。 |
| `bboxes[]` | `https://protobuf.dev/reference/protobuf/google.protobuf#list-value` 邊界框，即影像上標示出找到之 AnnotationSpec 的矩形。順序與 ID 一致。每個邊界框是由 4 個數字 `xMin`、`xMax`、`yMin` 和 `yMax` 組成的陣列，代表該框的極值座標。這些座標相對於影像大小，0,0 點位於影像左上角。 |

## ImageSegmentationPredictionResult

影像分割的預測輸出格式。

| Fields ||
|---|---|
| `category_mask` | `string` 一張 PNG 影像，遮罩中的每個像素代表原始影像中該像素被預測所屬的類別。此影像的大小與原始影像相同。AnntoationSpec 與顏色之間的對應關係可於模型的 metadata 中找到。模型會選擇最可能的類別；若沒有任何類別達到信賴閾值，該像素會被標記為背景。 |
| `confidence_mask` | `string` 一張單通道影像，以 8 位元無失真 PNG 編碼。此影像的大小與原始影像相同。對於特定像素，顏色越深表示對應像素在 categoryMask 中的類別正確性的信心越低。黑色表示完全沒有信心，白色表示完全有信心。 |

## TabularClassificationPredictionResult

表格分類的預測輸出格式。

| Fields ||
|---|---|
| `classes[]` | `string` 要分類的類別名稱，包含目標欄位的所有可能值。 |
| `scores[]` | `float` 模型對每個類別正確性的信心值，數值越高表示信心越高。第 N 個分數對應 classes 中的第 N 個類別。 |

## TabularRegressionPredictionResult

表格迴歸的預測輸出格式。

| Fields ||
|---|---|
| `value` | `float` 迴歸值。 |
| `lower_bound` | `float` 預測區間的下限。 |
| `upper_bound` | `float` 預測區間的上限。 |
| `quantile_values[]` | `float` 分位數值。 |
| `quantile_predictions[]` | `float` 分位數預測，與 quantileValues 一一對應。 |

## TextEmbedding

嵌入向量是由浮點數組成的向量（清單），代表文字的語意。嵌入向量可用來比較文字的相似度、分類文字或叢集文字。語意相近的文字會有相近的嵌入向量。

| Fields ||
|---|---|
| `values[]` | `float` 嵌入向量。向量的大小固定，由用於產生嵌入向量的模型決定。 |
| `statistics` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TextEmbedding.Statistics` 關於輸入文字的統計資料。 |

## Statistics

關於輸入文字的統計資料。

| Fields ||
|---|---|
| `token_count` | `int32` 輸入文字中的 token 數量。 |
| `truncated` | `bool` 輸入文字是否遭到截斷。若為 true，嵌入向量是根據輸入文字遭到截斷後的版本產生。輸入文字長度超過模型的輸入 token 上限時，就可能發生這種情況。 |

## TextEmbeddingPredictionResult

文字嵌入的預測輸出格式。LINT.IfChange 代表文字嵌入請求的預測結果。

| Fields ||
|---|---|
| `embeddings` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TextEmbedding` 根據輸入文字產生的嵌入。 |

## TextExtractionPredictionResult

文字擷取的預測輸出格式。

| Fields ||
|---|---|
| `ids[]` | `int64` 已識別之 AnnotationSpec 的資源 ID，依信賴度分數遞減排序。 |
| `display_names[]` | `string` 已識別之 AnnotationSpec 的顯示名稱，順序與 ID 一致。 |
| `text_segment_start_offsets[]` | `int64` 已識別出 AnnotationSpec 的文字區段的起始偏移量（包含在內）。以從文字片段開頭起算的零基字元數表示。 |
| `text_segment_end_offsets[]` | `int64` 已識別出 AnnotationSpec 的文字區段的結束偏移量（包含在內）。以從文字片段開頭起算的零基字元數表示。 |
| `confidences[]` | `float` 模型對預測 ID 正確性的信心值，數值越高表示信心越高。順序與 ID 相符。 |

## TextSentimentPredictionResult

文字情感分析的預測輸出格式。

| Fields ||
|---|---|
| `sentiment` | `int32` 介於 0（含）與 sentimentMax 標籤（含）之間的整數情感標籤，其中 0 對應最不正面情感，sentimentMax 則對應最正面情感。分數越高，文字片段中的情感越正面。注意：sentimentMax 是介於 1（含）與 10（含）之間的整數值。 |

## TftFeatureImportance

| Fields ||
|---|---|
| `context_weights[]` | `float` TFT 特徵重要性值。{context/horizon/attribute} 的每一對都應具有相同的形狀，因為權重與資料欄名稱相對應。 |
| `context_columns[]` | `string` |
| `horizon_weights[]` | `float` |
| `horizon_columns[]` | `string` |
| `attribute_weights[]` | `float` |
| `attribute_columns[]` | `string` |

## TimeSeriesForecastingPredictionResult

時間序列預測的預測輸出格式。

| Fields ||
|---|---|
| `value` | `float` 迴歸值。 |
| `quantile_values[]` | `float` 分位數值。 |
| `quantile_predictions[]` | `float` 分位數預測，與 quantileValues 一一對應。 |
| `tft_feature_importance` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.TftFeatureImportance` 僅在啟用 TFT 時使用。 |

## VideoActionRecognitionPredictionResult

影片動作辨識的預測輸出格式。

| Fields ||
|---|---|
| `id` | `string` 已識別的 AnnotationSpec 的資源 ID。 |
| `display_name` | `string` 已識別的 AnnotationSpec 的顯示名稱。 |
| `time_segment_start` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 影片時間區段的開始時間（含），該 AnnotationSpec 在此區段中被識別。以自影片開頭起算的秒數表示，小數部分精確至微秒，並在結尾加上 "s"。 |
| `time_segment_end` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 影片時間區段的結束時間（不含），該 AnnotationSpec 在此區段中被識別。以自影片開頭起算的秒數表示，小數部分精確至微秒，並在結尾加上 "s"。 |
| `confidence` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 模型對此預測之修正的信心值，數值越高表示信心越高。 |

## VideoClassificationPredictionResult

影片分類的預測輸出格式。

| Fields ||
|---|---|
| `id` | `string` 已識別的 AnnotationSpec 的資源 ID。 |
| `display_name` | `string` 已識別的 AnnotationSpec 的顯示名稱。 |
| `type` | `string` 預測的類型。可透過參數設定請求的類型。可能為以下其中之一：- segment-classification - shot-classification - one-sec-interval-classification |
| `time_segment_start` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 影片時間區段的開始時間（含），該 AnnotationSpec 在此區段中被識別。以自影片開頭起算的秒數表示，小數部分精確至微秒，並在結尾加上 "s"。請注意，對於「segment-classification」預測類型，此值等於輸入執行個體原本的「timeSegmentStart」；對於其他類型，則分別為某個鏡頭或一秒間隔的開始時間。 |
| `time_segment_end` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 影片時間區段的結束時間（不含），該 AnnotationSpec 在此區段中被識別。以自影片開頭起算的秒數表示，小數部分精確至微秒，並在結尾加上 "s"。請注意，對於「segment-classification」預測類型，此值等於輸入執行個體原本的「timeSegmentEnd」；對於其他類型，則分別為某個鏡頭或一秒間隔的結束時間。 |
| `confidence` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 模型對此預測之修正的信心值，數值越高表示信心越高。 |

## VideoGenerationModelResult

影片產生模型的預測結果。當您向影片產生模型請求預測時，模型會根據您的輸入產生影片，並傳回這些影片在 Google Cloud Storage 中的 URI。

| Fields ||
|---|---|
| `gcs_uris[]` | `string` 產生影片的 Google Cloud Storage URI 清單。對於預測請求中的每個輸入執行個體，模型可能會產生一部或多部影片。這個欄位提供這些影片各自的 Google Cloud Storage URI。 |

## VideoObjectTrackingPredictionResult

影片物件追蹤的預測輸出格式。

| Fields ||
|---|---|
| `id` | `string` 已識別的 AnnotationSpec 的資源 ID。 |
| `display_name` | `string` 已識別的 AnnotationSpec 的顯示名稱。 |
| `time_segment_start` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 已偵測到物件執行個體的影片時間區段的起始點（含該點）。以自影片開始起算的秒數表示，小數精確度最高至微秒，結尾加上 "s"。 |
| `time_segment_end` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 已偵測到物件執行個體的影片時間區段的結束點（含該點）。以自影片開始起算的秒數表示，小數精確度最高至微秒，結尾加上 "s"。 |
| `confidence` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 模型對此預測之修正的信心值，數值越高表示信心越高。 |
| `frames[]` | `https:///frame/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VideoObjectTrackingPredictionResult.Frame` 已偵測到單一物件執行個體的影片所有影格。這些影格中的邊界框所標示的是同一個物件。 |

## Frame

欄位 `xMin`、`xMax`、`yMin` 與 `yMax` 是指邊界框，也就是影片影格上標示出找到的 AnnotationSpec 的矩形。座標是相對於影格大小而言的，0,0 點位於影格的左上角。

| Fields ||
|---|---|
| `time_offset` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 已偵測到物件的影片時間（影格）。以自影片開始起算的秒數表示，小數精確度最高至微秒，結尾加上 "s"。 |
| `x_min` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 邊界框最左側的座標。 |
| `x_max` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 邊界框最右側的座標。 |
| `y_min` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 邊界框最上方的座標。 |
| `y_max` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 邊界框最下方的座標。 |

## VirtualTryOnModelResult

表示 Virtual Try-On 預測的輸出。

| Fields ||
|---|---|
| `images[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VirtualTryOnModelResult.Image` 產生的圖片清單。傳回的圖片數量等於請求中提供的 `sample_count` 參數。 |

## Image

包含產生的圖片，或說明圖片遭到篩除原因的資訊。

| Fields ||
|---|---|
| `mime_type` | `string` 產生圖片的 MIME 類型。支援的值如下：\* `image/png` \* `image/jpeg` |
| Union field `data`。產生的圖片資料或篩選原因。`data` 只能是下列其中之一： ||
| `bytes_base64_encoded` | `string` 產生的圖片，以 base64 編碼的位元組字串表示。 |
| `gcs_uri` | `string` 儲存產生圖片的 Google Cloud Storage URI。 |
| `rai_filtered_reason` | `string` 產生圖片遭到 Responsible AI 檢查篩除的原因。如果這個欄位存在，就不會傳回圖片。 |

## VisionEmbeddingModelResult

大型視覺模型嵌入請求的預測結果。嵌入是以向量表示的資料，例如圖片、文字或影片。此模型產生的嵌入可用於圖片檢索、相似度比較與分類等工作。嵌入向量的維度為 1024。

| Fields ||
|---|---|
| `image_embedding` | `https://protobuf.dev/reference/protobuf/google.protobuf#list-value` 根據輸入圖片產生的嵌入。若預測請求包含圖片，系統會填入此欄位。 |
| `text_embedding` | `https://protobuf.dev/reference/protobuf/google.protobuf#list-value` 根據輸入文字產生的嵌入。若預測請求包含文字，系統會填入此欄位。 |
| `video_embeddings[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1/schema/predict.prediction#google.cloud.aiplatform.v1.schema.predict.prediction.VisionEmbeddingModelResult.VideoEmbedding` 根據輸入影片產生的嵌入。若預測請求包含影片，系統會填入此欄位。影片會切成 1 秒一段，每段各產生一個嵌入。 |

## VideoEmbedding

包含影片特定時間區段的嵌入資料。

| Fields ||
|---|---|
| `start_offset_sec` | `int32` 此嵌入所代表的影片區段開始時間，以影片開頭起算的秒數表示。 |
| `end_offset_sec` | `int32` 此嵌入所代表的影片區段結束時間，以影片開頭起算的秒數表示。 |
| `embedding` | `https://protobuf.dev/reference/protobuf/google.protobuf#list-value` 此影片區段的 1024 維嵌入向量。 |