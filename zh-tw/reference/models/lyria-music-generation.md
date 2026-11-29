---
title: "Lyria 音樂生成"
original_title: "Lyria music generation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/lyria-music-generation"
lastmod: "2026-11-20T00:25:38+00:00"
---

Lyria 是全新基礎模型，用於高品質音訊生成，能夠從文字提示詞建立多樣的聲音景觀與音樂作品。Lyria 讓使用者能夠從文字提示詞生成高品質的器樂音樂。

若要在主控台中探索此模型，請參閱 Gemini Enterprise Agent Platform Model Garden 中的 Lyria 模型資訊卡（可透過 Media Studio 分頁存取）。

[在 Agent Studio 中試用 Lyria](https://console.cloud.google.com/agent-platform/studio/media/music)


[在 Colab 中試用 Lyria](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/music/getting-started/lyria2_music_generation.ipynb)

## 支援的模型

Lyria API 支援下列模型：

- `lyria-002`

## HTTP 請求

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://LOCATION[-aiplatform.googleapis.com/v1/projects/](https://-aiplatform.googleapis.com/v1/projects/)PROJECT_ID/locations/LOCATION/publishers/google/models/lyria-002:predict \
  -d '{
    "instances": [
      {
        "prompt": "string",
        "negative_prompt": "string", // Optional
        "seed": 0 // Optional. Cannot be used with sample_count.
      }
    ],
    "parameters": {
      "sample_count": 1 // Optional. Cannot be used with seed.
    }
  }'
```

使用下列參數搭配 Lyria 模型。如需更多資訊，請參閱 Lyria Model Garden 資訊卡詳細資料。

| 參數 ||
|---|---|
| `prompt`（在 `instances` 物件中） | `string` 必填。要產生之音訊的美式英文 (en-us) 文字說明。範例：*"一首節奏快速、充滿活力的電子舞曲。"* |
| `negative_prompt`（在 `instances` 物件中） | `string` 選填。要從產生音訊中排除內容的說明。範例：*"人聲、慢速節奏"* |
| `seed`（在 `instances` 物件中） | `integer` 選填。用於確定性產生的種子。若提供，模型會嘗試在相同的提示詞和其他參數下產生相同音訊。無法在同一請求中與 `sample_count` 一起使用。範例：`12345` |
| `sample_count`（在 `parameters` 物件中） | `integer` 選填。要產生的音訊樣本數。若未指定且未使用 seed，預設為 1。無法在同一請求中與 `seed` 一起使用。範例：`2` |

## 範例請求

使用下列請求從文字提示詞生成器樂音樂：

### 文字轉音樂生成請求

### curl

```
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/lyria-002:predict \
-d '{
  "instances": [
    {
      "prompt": "A calm acoustic folk song with a gentle guitar melody and soft strings.",
      "negative_prompt": "drums, electric guitar",
      "seed": 98765
    }
  ],
  "parameters": {}
}'
```

### JSON

此範例使用 `seed` 來產生可重現的輸出。

```
{
  "instances": [
    {
      "prompt": "A calm acoustic folk song with a gentle guitar melody and soft strings.",
      "negative_prompt": "drums, electric guitar",
      "seed": 98765
    }
  ],
  "parameters": {}
}

```

### 含 sample_count 的 JSON

這個範例使用 `sample_count` 產生多個樣本。

若要使用 Lyria API 測試文字提示詞，請將 POST 請求傳送至發布者模型端點。下列範例會從 `instances` 物件中省略 `seed`，並在 `parameters` 物件中使用 `sample_count` 來產生多個樣本。

```
{
  "instances": [
    {
      "prompt": "A calm acoustic folk song with a gentle guitar melody and soft strings.",
      "negative_prompt": "drums, electric guitar"
    }
  ],
  "parameters": {
    "sample_count": 2
  }
}

```

## 回應主體

成功的請求會傳回包含所產生音訊資料的 JSON 物件。每個產生的音訊片段長度為 30 秒，並以 48kHz 取樣率的 WAV 音訊檔提供。

```json
{
  "predictions": [
    {
      "audioContent": "BASE64_ENCODED_WAV_STRING_SAMPLE_1",
      "mimeType": "audio/wav"
    }
    // Additional audio samples will be listed here if sample_count > 1
    // e.g.,
    //{"audioContent": "BASE64_ENCODED_WAV_STRING_SAMPLE_2",
    // "mimeType": "audio/wav"
    //}
  ],
  "deployedModelId": "xxxxxxxxxxxxxxx", // Actual ID may vary based on deployment
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/lyria-002",
  "modelDisplayName": "Lyria 2"
}
```

| 回應元素 ||
|---|---|
| `predictions` | `array` 產生的音訊樣本陣列。陣列中的每個物件代表一個音訊片段。 |
| `predictions[].audioContent` | `string` 所產生 WAV 音訊資料的 Base64 編碼字串。 |
| `predictions[].mimeType` | `string` 音訊資料的 MIME 類型。對於 Lyria，這是 `"audio/wav"`。 |
| `deployedModelId` | `string` 處理該請求的已部署模型 ID（如果適用於該端點類型）。 |
| `model` | `string` 處理該請求之模型的完整資源名稱。 |
| `modelDisplayName` | `string` 模型的顯示名稱。 |

## 最佳做法與限制

請參閱 Lyria 模型卡，以取得有關
提示詞撰寫、語言支援（提示詞僅支援美式英文）、產生時間、
輸出格式（WAV、48 kHz、30 秒純樂器片段）、安全措施，以及
部署資訊的詳細最佳做法。

重點：

- **詳細提示詞：** 通常可產生更好的音訊。
- **指定：** 曲風、情緒、樂器編制、速度。
- **負面提示：** 使用 `negative_prompt` 排除特定元素。
- **輸出：** 30 秒 WAV 音訊片段，48 kHz，僅限純樂器。
- **安全：** 會套用內容安全篩選器、背誦檢查、藝術家意圖檢查與 SynthID 浮水印。

## 定價

Lyria 2 的使用價格為每產生 30 秒的輸出音樂 $0.06。如需
更多詳細資訊，請參閱
[生成式 AI 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 更多資訊

- 進一步瞭解 [Gemini Enterprise 上的
  生成式 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/beginners-guide)。
- 如需 Lyria 的概覽，請參閱 Model Garden (Media Studio) 中提供的模型卡。

## 後續步驟

- 在 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/media/music) 試用 Lyria。
- 請檢閱 [Google Cloud 服務條款](https://cloud.google.com/terms)
- 請閱讀 [生成式 AI 產品的附加條款](https://policies.google.com/terms/generative-ai)。