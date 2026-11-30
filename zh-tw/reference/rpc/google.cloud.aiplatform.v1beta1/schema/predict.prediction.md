---
title: "預測結果"
original_title: "Predict Prediction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction"
lastmod: "2026-07-22T17:38:06+00:00"
---

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.ClassificationPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.ImageObjectDetectionPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.ImageSegmentationPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TabularClassificationPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TabularRegressionPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TextEmbedding` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TextEmbedding.Statistics` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TextEmbeddingPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TextExtractionPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TextSentimentPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TftFeatureImportance` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TimeSeriesForecastingPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VideoActionRecognitionPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VideoClassificationPredictionResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VideoGenerationModelResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VideoObjectTrackingPredictionResult` （訊息）
- `https:///frame/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VideoObjectTrackingPredictionResult.Frame` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VirtualTryOnModelResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VirtualTryOnModelResult.Image` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VisionEmbeddingModelResult` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VisionEmbeddingModelResult.VideoEmbedding` （訊息）

## ClassificationPredictionResult

圖片與文字分類的預測輸出格式。

| Fields ||
|---|---|
| `ids[]` | `int64` 已識別的 AnnotationSpec 資源 ID。 |
| `display_names[]` | `string` 已識別的 AnnotationSpec 顯示名稱，順序與 ID 相符。 |
| `confidences[]` | `float` 模型對預測 ID 正確性的信心，數值越高表示信心越高。順序與 ID 相符。 |

## ImageObjectDetectionPredictionResult

圖片物件偵測的預測輸出格式。

| Fields ||
|---|---|
| `ids[]` | `int64` 已識別的 AnnotationSpec 資源 ID，依信心分數遞減排序。 |
| `display_names[]` | `string` 已識別的 AnnotationSpec 顯示名稱，順序與 ID 相符。 |
| `confidences[]` | `float` 模型對預測 ID 正確性的信心，數值越高表示信心越高。順序與 ID 相符。 |
| `bboxes[]` | `https://protobuf.dev/reference/protobuf/google.protobuf#list-value` 邊界框，即圖片上用於標示所找到 AnnotationSpec 的矩形，順序與 ID 相符。每個邊界框是由 4 個數字組成的陣列：`xMin`、`xMax`、`yMin` 和 `yMax`，代表該方框的極值座標。這些座標相對於圖片大小，且 0,0 點位於圖片左上角。 |

## ImageSegmentationPredictionResult

圖片分割的預測輸出格式。

| Fields ||
|---|---|
| `category_mask` | `string` 一張 PNG 圖片，其中遮罩的每個像素代表原始圖片中該像素預測所屬的類別。此圖片的大小與原始圖片相同。AnntoationSpec 與顏色之間的對應關係可於模型的中繼資料中找到。模型會選擇最可能的類別；如果沒有任何類別達到信心閾值，該像素會標示為背景。 |
| `confidence_mask` | `string` 單通道圖片，以 8 位元無失真 PNG 編碼。此圖片的大小與原始圖片相同。對於特定像素，顏色越深，表示對應像素在 categoryMask 中 cateogry 正確性的信心越低。黑色表示毫無信心，白色表示完全有信心。 |

## TabularClassificationPredictionResult

表格分類的預測輸出格式。

| Fields ||
|---|---|
| `classes[]` | `string` 正在分類的類別名稱，包含目標資料欄的所有可能值。 |
| `scores[]` | `float` 模型對每個類別正確性的信心，數值越高表示信心越高。第 N 個分數對應 classes 中的第 N 個類別。 |

## TabularRegressionPredictionResult

表格迴歸的預測輸出格式。

| Fields ||
|---|---|
| `value` | `float` 迴歸值。 |
| `lower_bound` | `float` 預測區間的下限。 |
| `upper_bound` | `float` 預測區間的上限。 |
| `quantile_values[]` | `float` 分位數值。 |
| `quantile_predictions[]` | `float` 分位數預測結果，與 quantile_values 一一對應。 |

## TextEmbedding

嵌入是由浮點數組成的向量（清單），代表文字的語意。嵌入可用於比較文字的相似度、分類文字或將文字分群。語意相似的文字會有相似的嵌入向量。

| Fields ||
|---|---|
| `values[]` | `float` 嵌入向量。向量的大小固定，由用於生成嵌入的模型決定。 |
| `statistics` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TextEmbedding.Statistics` 關於輸入文字的統計資料。 |

## Statistics

關於輸入文字的統計資料。

| Fields ||
|---|---|
| `token_count` | `int32` 輸入文字中的 token 數量。 |
| `truncated` | `bool` 輸入文字是否遭到截斷。如果為 true，表示嵌入是根據截斷版本的輸入文字生成。這種情況可能發生在輸入文字長於模型的輸入 token 上限時。 |

## TextEmbeddingPredictionResult

文字嵌入的預測輸出格式。LINT.IfChange 代表文字嵌入請求的預測結果。

| Fields ||
|---|---|
| `embeddings` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TextEmbedding` 根據輸入文字生成的嵌入。 |

## TextExtractionPredictionResult

文字擷取的預測輸出格式。

| Fields ||
|---|---|
| `ids[]` | `int64` 已識別的 AnnotationSpec 資源 ID，依信心分數遞減排序。 |
| `display_names[]` | `string` 已識別的 AnnotationSpec 顯示名稱，順序與 ID 相符。 |
| `text_segment_start_offsets[]` | `int64` 已識別 AnnotationSpec 的文字片段的開始偏移量（含），以自文字片段開頭起算的零起始字元數表示。 |
| `text_segment_end_offsets[]` | `int64` 已識別 AnnotationSpec 的文字片段的結束偏移量（含），以自文字片段開頭起算的零起始字元數表示。 |
| `confidences[]` | `float` 模型對預測 ID 正確性的信心，數值越高表示信心越高。順序與 ID 相符。 |

## TextSentimentPredictionResult

文字情感的預測輸出格式

| Fields ||
|---|---|
| `sentiment` | `int32` 介於 0（含）與 sentimentMax 標籤（含）之間的整數情感標籤，其中 0 對應最不正面情感，sentimentMax 對應最正面情感。分數越高，文字片段中的情感越正面。注意：sentimentMax 是介於 1（含）與 10（含）之間的整數值。 |

## TftFeatureImportance

| Fields ||
|---|---|
| `context_weights[]` | `float` TFT 特徵重要性值。{context/horizon/attribute} 的每個配對應具有相同形狀，因為權重與資料欄名稱相對應。 |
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
| `quantile_predictions[]` | `float` 分位數預測結果，與 quantile_values 一一對應。 |
| `tft_feature_importance` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.TftFeatureImportance` 僅在啟用 TFt 時使用這些值。 |

## VideoActionRecognitionPredictionResult

影片動作辨識的預測輸出格式。

| Fields ||
|---|---|
| `id` | `string` 已識別的 AnnotationSpec 資源 ID。 |
| `display_name` | `string` 已識別的 AnnotationSpec 顯示名稱。 |
| `time_segment_start` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 已識別 AnnotationSpec 的影片時間片段的開始時間（含），以自影片開始起算的秒數表示，小數精確度最高可達微秒，結尾附加 "s"。 |
| `time_segment_end` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 已識別 AnnotationSpec 的影片時間片段的結束時間（不含），以自影片開始起算的秒數表示，小數精確度最高可達微秒，結尾附加 "s"。 |
| `confidence` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 模型對此預測之修正的信心，數值越高表示信心越高。 |

## VideoClassificationPredictionResult

影片分類的預測輸出格式。

| Fields ||
|---|---|
| `id` | `string` 已識別的 AnnotationSpec 資源 ID。 |
| `display_name` | `string` 已識別的 AnnotationSpec 顯示名稱。 |
| `type` | `string` 預測的類型。請求的類型可透過參數設定。此值會是下列其中之一：- segment-classification - shot-classification - one-sec-interval-classification |
| `time_segment_start` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 已識別 AnnotationSpec 的影片時間片段的開始時間（含），以自影片開始起算的秒數表示，小數精確度最高可達微秒，結尾附加 "s"。 請注意，對於 'segment-classification' 預測類型，此值等於輸入執行個體中原始的 'timeSegmentStart'；對於其他類型，此值分別是鏡頭或 1 秒間隔的開始時間。 |
| `time_segment_end` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 已識別 AnnotationSpec 的影片時間片段的結束時間（不含），以自影片開始起算的秒數表示，小數精確度最高可達微秒，結尾附加 "s"。 請注意，對於 'segment-classification' 預測類型，此值等於輸入執行個體中原始的 'timeSegmentEnd'；對於其他類型，此值分別是鏡頭或 1 秒間隔的結束時間。 |
| `confidence` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 模型對此預測之修正的信心，數值越高表示信心越高。 |

## VideoGenerationModelResult

影片生成模型的預測結果。當您向影片生成模型請求預測時，模型會根據您的輸入生成影片，並傳回這些影片在 Google Cloud Storage 中的 URI。

| Fields ||
|---|---|
| `gcs_uris[]` | `string` 生成影片的 Google Cloud Storage URI 清單。針對預測請求中的每個輸入執行個體，模型可能會生成一部或多部影片。此欄位提供每部影片的 Google Cloud Storage URI。 |

## VideoObjectTrackingPredictionResult

影片物件追蹤的預測輸出格式。

| Fields ||
|---|---|
| `id` | `string` 已識別的 AnnotationSpec 資源 ID。 |
| `display_name` | `string` 已識別的 AnnotationSpec 顯示名稱。 |
| `time_segment_start` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 已偵測到物件執行個體的影片時間片段的開始時間（含），以自影片開始起算的秒數表示，小數精確度最高可達微秒，結尾附加 "s"。 |
| `time_segment_end` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 已偵測到物件執行個體的影片時間片段的結束時間（含），以自影片開始起算的秒數表示，小數精確度最高可達微秒，結尾附加 "s"。 |
| `confidence` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 模型對此預測之修正的信心，數值越高表示信心越高。 |
| `frames[]` | `https:///frame/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VideoObjectTrackingPredictionResult.Frame` 影片中偵測到單一物件執行個體的所有影格。影格中的邊界框指向同一物件。 |

## Frame

`xMin`、`xMax`、`yMin` 和 `yMax` 欄位是指邊界框，即影片影格上用於標示所找到 AnnotationSpec 的矩形。座標相對於影格大小，且 0,0 點位於影格左上角。

| Fields ||
|---|---|
| `time_offset` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 影片中偵測到物件的時間（影格），以自影片開始起算的秒數表示，小數精確度最高可達微秒，結尾附加 "s"。 |
| `x_min` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 邊界框的最左座標。 |
| `x_max` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 邊界框的最右座標。 |
| `y_min` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 邊界框的最上座標。 |
| `y_max` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 邊界框的最下座標。 |

## VirtualTryOnModelResult

代表虛擬試穿預測的輸出內容。

| Fields ||
|---|---|
| `images[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VirtualTryOnModelResult.Image` 生成圖片的清單。傳回的圖片數量等於請求中提供的 `sample_count` 參數值。 |

## Image

包含生成的圖片，或說明圖片遭到篩選的原因。

| Fields ||
|---|---|
| `mime_type` | `string` 生成圖片的 MIME 類型。支援的值：\* `image/png` \* `image/jpeg` |
| Union field `data`。生成的圖片資料或篩選原因。`data` 只能是下列其中之一： ||
| `bytes_base64_encoded` | `string` 以 base64 編碼位元組字串編碼的生成圖片。 |
| `gcs_uri` | `string` 儲存生成圖片的 Google Cloud Storage URI。 |
| `rai_filtered_reason` | `string` 生成圖片遭到 Responsible AI 檢查篩選的原因。如果此欄位存在，系統不會傳回圖片。 |

## VisionEmbeddingModelResult

大型視覺模型嵌入請求的預測結果。嵌入是圖片、文字或影片等資料的向量化表示法。此模型產生的嵌入可用於圖片擷取、相似度比較與分類等工作。嵌入向量的維度為 1024。

| Fields ||
|---|---|
| `image_embedding` | `https://protobuf.dev/reference/protobuf/google.protobuf#list-value` 根據輸入圖片生成的嵌入。如果預測請求包含圖片，系統會填入此欄位。 |
| `text_embedding` | `https://protobuf.dev/reference/protobuf/google.protobuf#list-value` 根據輸入文字生成的嵌入。如果預測請求包含文字，系統會填入此欄位。 |
| `video_embeddings[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1/schema/predict.prediction#google.cloud.aiplatform.v1beta1.schema.predict.prediction.VisionEmbeddingModelResult.VideoEmbedding` 根據輸入影片生成的嵌入。如果預測請求包含影片，系統會填入此欄位。影片會切分為 1 秒的片段，並針對每個片段生成嵌入。 |

## VideoEmbedding

包含影片特定時間片段的嵌入資料。

| Fields ||
|---|---|
| `start_offset_sec` | `int32` 此嵌入所代表的影片片段的開始時間，以自影片開頭起算的秒數為單位。 |
| `end_offset_sec` | `int32` 此嵌入所代表的影片片段的結束時間，以自影片開頭起算的秒數為單位。 |
| `embedding` | `https://protobuf.dev/reference/protobuf/google.protobuf#list-value` 此影片片段的 1024 維嵌入向量。 |