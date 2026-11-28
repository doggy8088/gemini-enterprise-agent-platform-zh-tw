---
title: "影片"
original_title: "Video"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/video"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁提供使用監督式學習，針對影片資料微調 Gemini 的先決條件與詳細操作說明。

## 使用案例

微調可讓你將基礎 Gemini 模型調整為適用於專門工作的模型。以下是一些影片使用案例：

- **自動影片摘要**：微調 LLM，為長影片產生簡潔連貫的摘要，擷取主要主題、事件與敘事。這對內容探索、封存與快速檢視都很有幫助。

- **精細的事件辨識與定位**：微調可讓 LLM 以更高的準確度，在影片時間軸中辨識並定位特定的動作、事件或物件。例如，找出行銷影片中某項產品出現的所有片段，或運動畫面中的特定動作。

- **內容審核**：專門的微調可提升 LLM 偵測影片中敏感、不當或違反政策內容的能力，不只是簡單的物件偵測，還能理解脈絡與細微差異。

- **影片字幕與副標題**：這雖然已是常見應用，微調仍可提升自動產生字幕與副標題的準確度、流暢度與脈絡感知能力，包括對非語言線索的描述。

## 限制

- **影片檔案大小上限**：100MB。這對大型影片檔案可能不夠用。以下是一些建議的因應方式：
  - 如果大型檔案很少，將這些檔案從 JSONL 檔案中排除，不要納入。
  - 如果資料集中有許多無法忽略的大型檔案，降低檔案的視覺解析度。這可能會影響效能。
  - 將影片分段，把檔案大小限制在 100MB 以內，並使用分段後的影片進行微調。務必將對應原始影片的時間戳記註解改為新的（分段後）影片時間軸。
- **每個範例的影片長度上限**：每個範例限 1 部影片。使用 `MEDIA_RESOLUTION_HIGH` 或 `MEDIA_RESOLUTION_MEDIUM` 時可達 5 分鐘，使用 `MEDIA_RESOLUTION_LOW` 時可達 20 分鐘。
- **被捨棄的範例**：如果範例中的影片長度超過支援的上限，該範例會從資料集中捨棄。被捨棄的範例不會計費，也不會用於訓練。如果資料集有超過 10% 被捨棄，工作會在訓練開始前失敗並顯示錯誤訊息。
- **不支援混用不同的媒體解析度**：整個訓練資料集中每個範例的 `mediaResolution` 值必須一致。用於訓練與驗證的 JSONL 檔案中，所有行的 `mediaResolution` 值都應相同。

## 資料集格式

`fileUri` 欄位指定資料集的位置。它可以是 Cloud Storage 值區中某個檔案的 URI，也可以是公開可用的 HTTP 或 HTTPS URL。

`mediaResolution` 欄位用來指定輸入影片每個影格的 token 數量。以下說明支援模型的 token 數量：

- **Gemini 2.5**：

  - `MEDIA_RESOLUTION_LOW`：每個影格 64 個 token

  - `MEDIA_RESOLUTION_MEDIUM` 與 `MEDIA_RESOLUTION_HIGH`：每個影格 256 個 token

  使用 `MEDIA_RESOLUTION_LOW` 的模型微調速度，大約是使用 `MEDIA_RESOLUTION_MEDIUM` 或 `MEDIA_RESOLUTION_HIGH` 的 4 倍，效能提升幅度則很小。
- **Gemini 3**：

  token 數量與基礎模型相同。詳情請參閱
  [媒體解析度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3#media-resolution)。

使用影片片段進行訓練與驗證時，影片片段位於 `videoMetadata` 欄位中。微調期間，這個資料點會解碼為從指定影片檔案擷取的片段資訊，從時間戳記 `startOffset`（開始位移，單位為秒）到 `endOffset` 為止。

如要查看一般格式範例，請參閱
[Gemini 資料集範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data.md.txt#dataset-example)。

以下各節提供影片資料集格式範例。

### 使用完整影片進行訓練與驗證時的 JSON 結構範例

這個結構會以單行形式加入 JSONL 檔案。

````json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "fileUri": "gs://<path to the mp4 video file>",
            "mimeType": "video/mp4"
          },
        },
        {
          "text": "
          You are a video analysis expert. Detect which animal appears in the
          video.The video can only have one of the following animals: dog, cat,
          rabbit.\n Output Format:\n Generate output in the following JSON
          format:\n
          [{\n
            \"animal_name\": \"<CATEGORY>\",\n
          }]\n"
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "```json\n[{\"animal_name\": \"dog\"}]\n```"
        }
       ]
    },
  ],
  "generationConfig": {
    "mediaResolution": "MEDIA_RESOLUTION_LOW"
  }
}
````

（僅限 Gemini 3 及後續模型）從 Gemini 3 模型開始，你也可以[為個別媒體 `Part` 設定媒體解析度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3.md.txt#media-resolution-by-part)。這樣你就能在資料集中混用不同解析度（例如，為某個項目設定 `MEDIA_RESOLUTION_HIGH`，為另一個項目設定 `MEDIA_RESOLUTION_LOW`）。如要進一步瞭解 Part 層級解析度及其對應的 token 數量，請參閱[媒體解析度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3#media-resolution)。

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
            "fileUri": "gs://<path to the mp4 video file>",
            "mimeType": "video/mp4"
          }
        },
        {
          "fileData": {
            "fileUri": "gs://<path to the mp4 video file>",
            "mimeType": "video/mp4"
          },
          "mediaResolution": {
            "level": "MEDIA_RESOLUTION_HIGH"
          }
        },
        {
          "text": "Describe these videos in detail."
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "Video 1 is low resolution while video 2 is sharp and clear"
        }
      ]
    }
  ],
  "generationConfig": {
    "mediaResolution": "MEDIA_RESOLUTION_LOW"
  }
}
```

### 使用影片片段進行訓練與驗證時的 JSON 結構範例

這個結構會以單行形式加入 JSONL 檔案。

````json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "fileUri": "gs://<path to the mp4 video file>",
            "mimeType": "video/mp4"
          },
         "videoMetadata": {
            "startOffset": "5s",
            "endOffset": "25s"
          }
        },
        {
          "text": "
          You are a video analysis expert. Detect which animal appears in the
          video.The video can only have one of the following animals: dog, cat,
          rabbit.\n Output Format:\n Generate output in the following JSON
          format:\n
          [{\n
            \"animal_name\": \"<CATEGORY>\",\n
          }]\n"
       }
      ]
   },
   {
      "role": "model",
      "parts": [
        {
          "text": "```json\n[{\"animal_name\": \"dog\"}]\n```"
        }
      ]
    },
  ],
"generationConfig": {
     "mediaResolution": "MEDIA_RESOLUTION_LOW"
  }
}
````

## 後續步驟

- 如要進一步瞭解影片微調，請參閱 [How to fine-tune Gemini 2.5 using
  videos via Gemini Enterprise Agent Platform](https://cloud.google.com/blog/products/ai-machine-learning/how-to-fine-tune-video-outputs-using-vertex-ai?e=48754805)。

- 如要進一步瞭解 Gemini 的圖片理解功能，請參閱我們的 [Image understanding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt) 文件。

- 如要開始微調，請參閱[使用監督式微調來微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use)