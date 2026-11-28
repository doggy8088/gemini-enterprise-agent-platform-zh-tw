---
title: "圖片"
original_title: "Image"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/image"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁提供使用監督式學習，針對圖片資料微調 Gemini 模型的前置需求與詳細操作說明。

> [!NOTE]
> **注意：** 本頁說明如何微調 Gemini 模型以進行**圖片理解與分析**（使用圖片資料作為輸入）。不支援微調圖片生成模型。如要引導生成的圖片朝向特定的視覺風格或主題，請參閱[使用 Gemini 產生圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt) or [使用 Gemini 編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images.md.txt).

## 使用案例

微調能讓您將基礎 Gemini 模型調整為適用於專門任務。以下是一些圖片使用案例：

- **產品型錄強化**：從圖片中擷取關鍵屬性（例如品牌、顏色、尺寸），自動建立並豐富您的產品型錄。
- **圖片審核**：微調模型以偵測並標示圖片中的不當或有害內容，確保更安全的線上體驗。
- **視覺檢測**：訓練模型辨識圖片中的特定物件或缺陷，自動化品質管控或檢測流程。
- **圖片分類**：提升特定領域的圖片分類準確度，例如醫療影像或衛星影像分析。
- **以圖片為基礎的推薦**：分析圖片以提供個人化推薦，例如建議相似產品或互補商品。
- **表格內容擷取**：從圖片內的表格擷取資料，並轉換為試算表或資料庫等結構化格式。

## 限制

- 每個範例的圖片數上限：30
- 圖片檔案大小上限：20MB

如要進一步瞭解圖片範例的需求，請參閱[圖片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt#image-requirements)頁面。

## 資料集格式

資料集的 `fileUri` 可以是 Cloud Storage 值區中檔案的 URI，也可以是公開可用的 HTTP 或 HTTPS 網址。

[`GenerationConfig` 物件的 `mediaResolution` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#MediaResolution)用於控制微調時所傳送媒體檔案的品質，與用來表示該媒體的 token 數量之間的取捨。較高的解析度能讓模型感知更多細節，進而使微調後的模型行為更細膩，但也會使用更多 tokens。這不會影響傳送給模型的圖片尺寸。未指定時，預設解析度為 `MEDIA_RESOLUTION_HIGH`。

### Gemini 3 及更早版本的 `mediaResolution`

以下為針對 Gemini 3 及更早版本微調圖片資料時，支援的 `mediaResolution` 值：

- `MEDIA_RESOLUTION_LOW`：64 tokens
- `MEDIA_RESOLUTION_MEDIUM`：256 tokens
- `MEDIA_RESOLUTION_HIGH`：256 tokens +（256 tokens \* 平移與掃描圖片的數量）

如要查看通用格式範例，請參閱 [Gemini 資料集範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data.md.txt#dataset-example)。

以下是一個圖片資料集的範例：

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "mimeType": "image/jpeg",
            "fileUri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini-2_0/image/longcap100/100.jpeg"
            }
        },
        {
          "text": "Describe this image in detail that captures the essence of it."
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "A man stands on a road, wearing a blue denim jacket, tan pants, and white sneakers. He has his hands in his pockets and is wearing a white t-shirt under his jacket. The man's pants are cuffed, and his shoes are white. The road is dark grey, and the leaves are green. The man is standing in the shade, and the light is shining on the ground."
        }
      ]
    }
  ],
  "generationConfig": {
    "mediaResolution": "MEDIA_RESOLUTION_LOW"
  }
}
```

### Gemini 3 及更新版本的 `mediaResolution`

對於 Gemini 3 及後續模型，您也可以[為個別媒體 `Part` 設定媒體解析度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3#media-resolution-by-part)。如此一來，您可以在資料集中混合不同的解析度（例如，為某個項目設定 `MEDIA_RESOLUTION_HIGH`，為另一個項目設定 `MEDIA_RESOLUTION_LOW`）。如要進一步瞭解 Part 層級解析度及其對應的 token 數量，請參閱[媒體解析度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3#media-resolution)。

`Part` 層級的媒體解析度設定優先於全域設定。

以下範例資料集同時在 `Part` 層級與全域層級設定媒體解析度：

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "mimeType": "image/jpeg",
            "fileUri": "gs://image.jpeg"
          }
        },
        {
          "fileData": {
            "mimeType": "image/jpeg",
            "fileUri": "gs://ultra_high_res_image.jpeg"
          },
          "mediaResolution": {
            "level": "MEDIA_RESOLUTION_HIGH"
          }
        },
        {
          "text": "Describe these images in detail."
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "Image 1 is low resolution while image 2 is sharp and clear"
        }
      ]
    }
  ],
  "generationConfig": {
    "mediaResolution": "MEDIA_RESOLUTION_LOW"
  }
}
```

### 範例資料集

您可以使用下列範例資料集，瞭解如何微調 Gemini 模型。如要使用這些資料集，請在建立文字模型監督式微調工作時，於適用的參數中指定其 URI。

如要使用範例微調資料集，請如下指定其位置：

```json
"training_dataset_uri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini-2_0/image/sft_train_data.jsonl",
```

如要使用範例驗證資料集，請如下指定其位置：

```json
"validation_dataset_uri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini-2_0/image/sft_validation_data.jsonl",
```

## 後續步驟

- 如要進一步瞭解 Gemini 的圖片理解能力，請參閱我們的[圖片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt)文件。
- 如要瞭解如何產生與編輯圖片，請參閱[使用 Gemini 產生圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt)與[使用 Gemini 編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images.md.txt)。
- 如要開始微調，請參閱[使用監督式微調來微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt)
