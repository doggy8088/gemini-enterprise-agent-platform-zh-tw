---
title: "套件 cloud.ai.large_models.vision"
original_title: "Package cloud.ai.large_models.vision"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision"
lastmod: "2026-06-09T17:57:02+00:00"
---

# 套件 cloud.ai.large_models.vision

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.GenerateVideoResponse` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.Image` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.Image.ImageSize` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.ImageRAIScores` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.Media` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.NamedBoundingBox` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.RaiInfo` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.SemanticFilterResponse` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.Video` （訊息）

## GenerateVideoResponse

產生影片回應。

| Fields ||
|---|---|
| `generated_samples[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.Media` 產生的樣本。 |
| `rai_media_filtered_count` | `int32` 指出是否有任何影片因 RAI 政策遭到篩選。 |
| `rai_media_filtered_reasons[]` | `string` 傳回 RAI 失敗原因（若有的話）。 |

## Image

圖片。

| Fields ||
|---|---|
| `encoding` | `string` 圖片編碼，編碼為 "image/png" 或 "image/jpg"。 |
| `image_rai_scores` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.ImageRAIScores` 產生圖片的 RAI 分數。 |
| `rai_info` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.RaiInfo` 圖片的 RAI 資訊。 |
| `semantic_filter_response` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.SemanticFilterResponse` 圖片的語意篩選資訊。 |
| `text` | `string` 用於 Imagen 的文字／擴充文字輸入。 |
| `image_size` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.Image.ImageSize` 圖片大小。圖片的尺寸。可自行回報，或根據圖片位元組計算。 |
| Union field `content`。`content` 只能是下列其中之一： ||
| `image` | `bytes` 原始位元組。 |
| `uri` | `string` 其他儲存空間的路徑（通常為 Google Cloud Storage）。 |

## ImageSize

圖片大小。

| Fields ||
|---|---|
| `width` | `int32` |
| `height` | `int32` |
| `channels` | `int32` |

## ImageRAIScores

傳回的產生圖片 RAI 分數。

| Fields ||
|---|---|
| `agile_watermark_detection_score` | `double` 圖片的 Agile 浮水印分數。 |

## Media

媒體。

| Fields ||
|---|---|
| Union field `type`。`type` 只能是下列其中之一： ||
| `image` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.Image` 圖片。 |
| `video` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.Video` 影片 |

## NamedBoundingBox

| Fields ||
|---|---|
| `x1` | `float` |
| `x2` | `float` |
| `y1` | `float` |
| `y2` | `float` |
| `classes[]` | `string` |
| `entities[]` | `string` |
| `scores[]` | `float` |

## RaiInfo

下一個 ID：6

| Fields ||
|---|---|
| `rai_categories[]` | `string` 要傳回的 RAI 類別資訊清單 |
| `scores[]` | `float` 對應至 RAI 類別的 RAI 分數清單。四捨五入至小數點後一位。 |
| `blocked_entities[]` | `string` 若偵測到遭封鎖的實體，列出封鎖清單中的遭封鎖實體。 |
| `model_name` | `string` 用於索引至 RaiFilterConfig 對應表的模型名稱。可能是 [imagegeneration@002-006](mailto:imagegeneration@002-006)、imagen-3.0-... API 端點名稱其中之一，或用於對應至不同篩選設定（genselfie、ai_watermark）的內部名稱，而非其 API 端點。 |

## SemanticFilterResponse

| Fields ||
|---|---|
| `passed_semantic_filter` | `bool` 當 EditConfig 中開啟語意篩選設定時，便會加入此回應。此回應會回報這張圖片是否通過語意篩選。若 passed_semantic_filter 為 false，系統會填入邊界框資訊，供使用者檢查語意篩選失敗的原因。 |
| `named_bounding_boxes[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/cloud.ai.large_models.vision#cloud.ai.large_models.vision.NamedBoundingBox` 未通過語意篩選的邊界框類別標籤。邊界框座標。 |

## Video

影片

| Fields ||
|---|---|
| `encoding` | `string` 影片編碼，例如 "video/mp4"。 |
| `text` | `string` 用於 Help Me Write 的文字／擴充文字輸入。 |
| Union field `content`。`content` 只能是下列其中之一： ||
| `video` | `bytes` 原始位元組。 |
| `uri` | `string` 其他儲存空間的路徑（通常為 Google Cloud Storage）。 |
| `encoded_video` | `string` Base 64 編碼的影片位元組。 |