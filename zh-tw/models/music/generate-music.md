---
title: "生成音樂"
original_title: "Generate music"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/music/generate-music"
lastmod: "2026-11-20T00:25:30+00:00"
---

您可以使用 Lyria 根據提示詞生成全新的音樂曲目。支援的介面包括 Google Cloud 主控台與 Gemini API API。

[在 Agent Platform 上試用 Lyria (Agent Platform Studio)](https://console.cloud.google.com/vertex-ai/studio/media/music)

### 事前準備

1. 為您的環境設定驗證。

   請選取您打算如何使用本頁面範例的分頁：

   ### Console


   使用 Google Cloud 主控台存取 Google Cloud 服務與 API 時，您不需要設定驗證。

   ### REST


   如要在本機開發環境中使用本頁面的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。
   1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
   2. 如果您使用外部身分識別提供者 (IdP)，必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   如需詳細資訊，請參閱 Google Cloud 驗證文件中的
   [使用 REST 時進行驗證](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

### Console


1. 在 Google Cloud 主控台中，前往 **Agent Studio \>
   Generate Media** \> **Generate media** 頁面。

   [Generate studio](https://console.cloud.google.com/vertex-ai/studio/media/music)
2. 按一下 **Music**。

3. 在 **Task** 選單中，選取 **Text-to-music**。

4. 在 **Model** 選單中，從列出的選項中選取模型。

5. 選用：在 **Input assets** 部分中，按一下 **Add**，為此請求加入素材。

6. 在 **Prompt** 方塊中，以美式英文輸入文字提示詞，
   描述要生成的音樂。

7. 按一下 **Run**。

   生成的音訊片段可供預覽，並可下載為 WAV 檔案。

<br />

### Lyria 3 REST


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
-
  `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：

  - `lyria-3-clip-preview`
  - `lyria-3-pro-preview`
- `TEXT_PROMPT`：用來引導音樂生成的文字提示詞。
- `IMAGE_URI`：選用：輸入圖片所在的 Cloud Storage URI。
- `IMAGE_DATABYTES`：選用：以 base64 編碼的輸入圖片。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "TEXT_PROMPT"
        },
        {
          "type": "image",
          "mime_type": "image/jpeg",
          "uri": "IMAGE_URI"
        },
        {
          "type": "image",
          "mime_type": "image/png",
          "data": "IMAGE_DATABYTES"
        }
      ]
    }
  ]
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
請求會傳回 interaction ID、狀態與生成的步驟。

```
{
  "id": "INTERACTION_ID",
  "status": "completed",
  "created": "CREATED_TIME",
  "updated": "UPDATE_TIME",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "LYRICS"
        }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "DESCRIPTION"
        }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "audio",
          "mime_type": "audio/mpeg",
          "data": "GENERATED_SONG_DATABYTES"
        }
      ]
    }
  ],
  "object": "interaction",
  "model": "lyria-3-pro-preview"
}
```

<br />

### Lyria 2 REST


使用 `predict` 方法傳送音樂生成請求。回應會直接包含音訊資料，如果回應是 JSON，通常會以 base64 編碼。

<br />


如需 `lyria-002` 模型請求的詳細資訊，請參閱
[`lyria-002` 模型 API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/lyria-music-generation.md.txt)。

如要生成音樂，請向模型的 `predict` 端點傳送 POST 請求。

**Request:**

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/lyria-002:predict \
  -d '{
    "instances": [
      {
        "prompt": "An uplifting and hopeful orchestral piece with a soaring string melody and triumphant brass.",
        "negative_prompt": " dissonant, minor key",
        "seed": 12345
      }
    ],
    "parameters": {
      // "sample_count": 1 // Use either seed or sample_count
    }
  }'
```

**Response:**

成功的請求會傳回包含生成音訊資料的 JSON 物件。內容大致如下：

```json
{
  "predictions": [
    {
      "audioContent": "BASE64_ENCODED_WAV_STRING_SAMPLE_1",
      "mimeType": "audio/wav"
    },
    {
      "audioContent": "BASE64_ENCODED_WAV_STRING_SAMPLE_2",
      "mimeType": "audio/wav"
    }
  ],
  "deployedModelId": "xxxxxxxxxxxxxxx",
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/lyria-002",
  "modelDisplayName": "Lyria 2"
}
```

接著，您可以將 `audioContent` 解碼 (base64)，取得 WAV 音訊檔案。每個片段長 32.8 秒。

## 後續步驟

- 在 [Lyria 音樂生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/music/music-gen-prompt-guide)中，了解如何撰寫有效的提示詞。

- 探索 [Lyria API
  參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/lyria-music-generation)。

- 探索 [Gemini Enterprise Agent Platform 上的其他生成式 AI 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models)。
