---
title: "從參考資料生成影片"
original_title: "Generate Videos From References"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references"
lastmod: "2026-11-24T17:57:08+00:00"
---

您可以使用 Gemini Enterprise Agent Platform 上的 Gemini Omni 或 Veo，運用參考圖片或影片來引導影片生成。

以下模型支援參考圖片：

**Gemini Omni**

Gemini Omni 可讓您使用參考圖片或影片，在生成影片時為模型提供額外輸入。

#### 點擊展開支援的模型

- [`gemini-omni-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview
- [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)
- [`gemini-omni-1.1-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview

**Veo**

Veo 可讓您使用參考主體圖片來引導生成的影片。您最多可提供三張單一人物、角色或產品的圖片。Veo 會在輸出影片中保留主體的外觀。

#### 點擊展開支援的模型

- [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001)
- [`veo-3.1-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001)

如需進一步瞭解如何撰寫有效的影片生成文字提示詞，請參閱[影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)。

[在 Colab 中試用 Gemini Omni](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)

## 事前準備

1. 為您的環境設定驗證。

   選取您打算如何使用本頁範例的頁籤：

   ### Console


   透過 Google Cloud 控制台存取 Google Cloud 服務與 API 時，不需要設定驗證。

   ### Python


   若要在本機開發環境中使用本頁的 Python 範例，請安裝並
   初始化 gcloud CLI，然後使用您的使用者憑證設定 Application Default Credentials。
   1.
      [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   2. 如果您使用外部身分提供者 (IdP)，必須先
      [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

   3.

      如果您使用本機殼層，請為您的使用者
      帳戶建立本機驗證憑證：

      ```bash
      gcloud auth application-default login
      ```

      如果您使用 Cloud Shell，則不需要這麼做。


      如果傳回驗證錯誤，且您使用外部身分提供者
      (IdP)，請確認您已
      [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   如需進一步資訊，請參閱
   [為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)
   （位於 Google Cloud 驗證文件中）。

   ### REST


   若要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。
   1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
   2. 如果您使用外部身分提供者 (IdP)，必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   如需進一步資訊，請參閱 Google Cloud 驗證文件中的[使用 REST 進行驗證](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 使用 Gemini Omni 與參考資料生成影片

使用 `gemini-omni-1.2-flash` 時，您可以生成長度 3 到 15
秒的影片（預覽模型為 3 到 10 秒）、指定
`generation_config.seed` 以取得可重現的結果，並附加自訂中繼資料
[labels](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt) (`labels`)，以便整理
請求並追蹤帳單費用。

### REST

影片生成可能需要超過一分鐘才能完成。您可以依工作流程，從以下幾種互動模式中選擇：

- **同步：無狀態**：將 `store` 設為 `false`，即可在單一請求中生成影片，且不會在伺服器上保留互動狀態。
- **同步：有狀態**：將 `store` 設為 `true`，即可保留互動狀態，讓您稍後擷取結果，或引用互動 ID 進行多輪影片編輯。
- **同步：有狀態串流**：將 `store` 與 `stream` 都設為 `true`，即可在模型生成過程中逐步接收模型想法，接著在單一 `step.delta` 事件 (`"type": "video"`) 中收到輸出影片。
- **非同步**：將 `background` 設為 `true`，即可在背景執行影片生成，稍後再使用互動 ID 擷取結果。

已儲存與非同步的互動最多保留 7 天。

在 `response_format` 中設定 `"delivery": "uri"` 時，您也必須指定 `gcs_uri`。當 `"delivery"` 為 `"uri"` 卻省略 `gcs_uri` 時，會傳回 `400 INVALID_ARGUMENT` 錯誤。

一元回應會在 `steps[].content[].uri` 中傳回 Cloud Storage URI，串流回應則在 `delta.uri` 中傳回。如要改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"` 並省略 `gcs_uri`（`"delivery"` 為 `"inline"` 時不支援 `gcs_uri`）。使用內嵌傳遞時，影片輸出會以 base64 編碼的位元組字串形式，連同 `"mime_type": "video/mp4"` 一併傳回，位置為 `steps[].content[].data`（一元 `POST` 與 `GET`）或 `delta.data`（SSE `step.delta`）。與文字或音訊 delta 不同，內嵌影片不會跨多個 `step.delta` 事件分塊傳遞——每部生成的影片都會在單一 `step.delta` 事件中，以一個完整的 base64 酬載傳遞。

對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配 `gcs_uri`，以避免龐大的 HTTP 或單一事件 SSE 回應酬載。

如需進一步瞭解如何透過 Interactions API 使用 Gemini Omni 模型，請參閱 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt)。

### 同步：無狀態


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用之模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_IMAGE_URI`：代表包含輸入圖片之 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `IMAGE_MIME`：代表圖片 MIME 類型的字串。可接受的值如下：
  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `image/heic`
  - `image/heif`
- `CLOUD_STORAGE_VIDEO_URI`：代表包含輸入影片之 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片之 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `OUTPUT_RESOLUTION`：


  選用：代表影片輸出解析度的字串。若未提供，輸出預設為 720p。


  `gemini-omni-1.2-flash` 與
  `gemini-omni-1.1-flash-preview` 支援以下
  值：
  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`


  `gemini-omni-flash-preview` 僅支援
  `"720p"`。
- `DURATION`：代表生成之影片檔案長度的字串。允許的字串為 `gemini-omni-1.2-flash` 介於 `3` 到 `15` 之間的整數（預覽模型為 `3` 到 `10`），後面加上代表秒數的 "s"。例如 `"10s"` 或 `"15s"`。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "store": false,
  "input": [
    {
      "type": "text",
      "text": "TEXT_PROMPT Use the image(s) as references to
      generate the video."
    },
    {
      "type": "image",
      "uri": "CLOUD_STORAGE_IMAGE_URI",
      "mime_type": "IMAGE_MIME"
    },
    {
      "type": "video",
      "uri": "CLOUD_STORAGE_VIDEO_URI",
      "mime_type": "VIDEO_MIME"
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "reference_to_video"
    }
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```回應包含一個互動，其中包括模型想法與一部輸出影片。

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-flash-preview",
  "status":"completed",
  "usage":{
    "total_tokens":479,
    "total_input_tokens":26,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    { 
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4" 
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```

### 同步：有狀態


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用之模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_IMAGE_URI`：代表包含輸入圖片之 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `IMAGE_MIME`：代表圖片 MIME 類型的字串。可接受的值如下：
  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `image/heic`
  - `image/heif`
- `CLOUD_STORAGE_VIDEO_URI`：代表包含輸入影片之 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片之 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `OUTPUT_RESOLUTION`：


  選用：代表影片輸出解析度的字串。若未提供，輸出預設為 720p。


  `gemini-omni-1.2-flash` 與
  `gemini-omni-1.1-flash-preview` 支援以下
  值：
  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`


  `gemini-omni-flash-preview` 僅支援
  `"720p"`。
- `DURATION`：代表生成之影片檔案長度的字串。允許的字串為 `gemini-omni-1.2-flash` 介於 `3` 到 `15` 之間的整數（預覽模型為 `3` 到 `10`），後面加上代表秒數的 "s"。例如 `"10s"` 或 `"15s"`。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "background": false,
  "store": true,
  "stream": false,
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "TEXT_PROMPT Use the image(s) as references to generate the video."
        },
        {
          "type": "image",
          "uri": "CLOUD_STORAGE_IMAGE_URI",
          "mime_type": "IMAGE_MIME"
        },
        {
          "type": "video",
          "uri": "CLOUD_STORAGE_VIDEO_URI",
          "mime_type": "VIDEO_MIME"
        }
      ]
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ]
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```回應包含一個互動，其中包括模型想法與一部輸出影片。

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-flash-preview",
  "status":"completed",
  "usage":{
    "total_tokens":479,
    "total_input_tokens":26,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    { 
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4" 
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```使用 `INTERACTION_ID` 取得生成的影片：


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `INTERACTION_ID`：請求中的互動 ID。


HTTP 方法與 URL：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer TOKEN" \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell


執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```回應格式與以下內容類似：

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-1.2-flash",
  "status":"completed",
  "usage":{
    "total_tokens":29435,
    "total_input_tokens":150,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "5 second, 9:16 video. Use the image as the first frame."
        },
        {
          "type": "image",
          "uri": "gs://some/path",
          "mime_type": "image/png"
        }
      ]
    },
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    { 
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4" 
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），`model_output` 步驟會在 `steps[].content[].data` 中傳回完整的影片（base64 編碼的位元組字串），並附帶 `"mime_type": "video/mp4"`，而不是 `uri`：

```
{
  "type": "model_output",
  "content": [
    {
      "type": "video",
      "data": "BASE64_ENCODED_VIDEO",
      "mime_type": "video/mp4"
    }
  ]
}
```

### 同步：有狀態串流


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用之模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_IMAGE_URI`：代表包含輸入圖片之 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `IMAGE_MIME`：代表圖片 MIME 類型的字串。可接受的值如下：
  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `image/heic`
  - `image/heif`
- `CLOUD_STORAGE_VIDEO_URI`：代表包含輸入影片之 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片之 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `OUTPUT_RESOLUTION`：


  選用：代表影片輸出解析度的字串。若未提供，輸出預設為 720p。


  `gemini-omni-1.2-flash` 與
  `gemini-omni-1.1-flash-preview` 支援以下
  值：
  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`


  `gemini-omni-flash-preview` 僅支援
  `"720p"`。
- `DURATION`：代表生成之影片檔案長度的字串。允許的字串為 `gemini-omni-1.2-flash` 介於 `3` 到 `15` 之間的整數（預覽模型為 `3` 到 `10`），後面加上代表秒數的 "s"。例如 `"10s"` 或 `"15s"`。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "background": false,
  "store": true,
  "stream": true,
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "TEXT_PROMPT Use the image(s) as references to generate the video."
        },
        {
          "type": "image",
          "uri": "CLOUD_STORAGE_IMAGE_URI",
          "mime_type": "IMAGE_MIME"
        },
        {
          "type": "video",
          "uri": "CLOUD_STORAGE_VIDEO_URI",
          "mime_type": "VIDEO_MIME"
        }
      ]
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ]
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```回應包含一個互動，其中包括模型想法與一部輸出影片。

```
event: interaction.created
data: {"interaction":{"id":"INTERACTION_ID","status":"in_progress","object":"interaction","model":"gemini-omni-flash-preview"},"event_type":"interaction.created"}

event: interaction.status_update
data: {"interaction_id":"INTERACTION_ID","status":"in_progress","event_type":"interaction.status_update"}

event: step.start
data: {"index":0,"step":{"type":"thought"},"event_type":"step.start"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"signature":"...","type":"thought_signature"},"event_type":"step.delta"}

event: step.stop
data: {"index":0,"event_type":"step.stop"}

event: step.start
data: {"index":1,"step":{"type":"model_output"},"event_type":"step.start"}

event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","uri":"gs://some/output_path/123.mp4","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.stop
data: {"index":1,"event_type":"step.stop"}

event: interaction.completed
data: {"interaction":{"id":"INTERACTION_ID","status":"completed","usage":{"total_tokens":17812,"total_input_tokens":21,"input_tokens_by_modality":[{"modality":"text","tokens":21}],"total_output_tokens":17376,"output_tokens_by_modality":[{"modality":"video","tokens":17376}],"total_thought_tokens":415},"created":"2026-08-12T21:26:20Z","updated":"2026-08-12T21:26:20Z","event_id":"EVENT_ID","object":"interaction","model":"gemini-omni-flash-preview"},"event_id":"EVENT_ID","event_type":"interaction.completed"}

event: done
data: [DONE]
```


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），影片 `step.delta` 事件會在 `delta.data` 中傳回影片位元組（base64 編碼字串），並附帶 `"mime_type": "video/mp4"`，而不是 `delta.uri`：

```
event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","data":"BASE64_ENCODED_VIDEO","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}
```


與文字 (`"type": "text"`) 或音訊
(`"type": "audio"`) delta 不同，內嵌影片不會跨
多個 `step.delta` 事件分塊傳遞。每部生成的影片都會在單一 `step.delta`
事件 (`"type": "video"`) 中，以一個完整的 base64 編碼酬載傳遞。請勿跨多個影片 `step.delta` 事件串接
`delta.data`。
對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配
Cloud Storage 值區 (`gcs_uri`)，以避免龐大的
單一事件 SSE 酬載。
使用 `INTERACTION_ID` 搭配 \`?stream=true\` 來串流已儲存的互動與生成的影片：


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `INTERACTION_ID`：請求中的互動 ID。


HTTP 方法與 URL：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer TOKEN" \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true"
```

#### PowerShell


執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true" | Select-Object -Expand Content
```回應是一串 Server-Sent Events (SSE)，格式與以下內容類似：

```
event: interaction.created
data: {"interaction":{"id":"INTERACTION_ID","status":"in_progress","object":"interaction","model":"gemini-omni-1.2-flash"},"event_type":"interaction.created"}

event: interaction.status_update
data: {"interaction_id":"INTERACTION_ID","status":"in_progress","event_type":"interaction.status_update"}

event: step.start
data: {"index":0,"step":{"type":"thought"},"event_type":"step.start"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"signature":"...","type":"thought_signature"},"event_type":"step.delta"}

event: step.stop
data: {"index":0,"event_type":"step.stop"}

event: step.start
data: {"index":1,"step":{"type":"model_output"},"event_type":"step.start"}

event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","uri":"gs://some/output_path/123.mp4","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.stop
data: {"index":1,"event_type":"step.stop"}

event: interaction.completed
data: {"interaction":{"id":"INTERACTION_ID","status":"completed","usage":{"total_tokens":17664,"total_input_tokens":21,"input_tokens_by_modality":[{"modality":"text","tokens":21}],"total_output_tokens":17376,"output_tokens_by_modality":[{"modality":"video","tokens":17376}],"total_thought_tokens":267},"created":"2026-08-12T21:33:08Z","updated":"2026-08-12T21:33:08Z","event_id":"EVENT_ID","object":"interaction","model":"gemini-omni-1.2-flash"},"event_id":"EVENT_ID","event_type":"interaction.completed"}

event: done
data: [DONE]
```


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），影片 `step.delta` 事件會在 `delta.data` 中傳回影片位元組（base64 編碼字串），並附帶 `"mime_type": "video/mp4"`，而不是 `delta.uri`：

```
event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","data":"BASE64_ENCODED_VIDEO","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}
```


與文字 (`"type": "text"`) 或音訊
(`"type": "audio"`) delta 不同，內嵌影片不會跨
多個 `step.delta` 事件分塊傳遞。每部生成的影片都會在單一 `step.delta`
事件 (`"type": "video"`) 中，以一個完整的 base64 編碼酬載傳遞。請勿跨多個影片 `step.delta` 事件串接
`delta.data`。
對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配
Cloud Storage 值區 (`gcs_uri`)，以避免龐大的
單一事件 SSE 酬載。

### 非同步


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用之模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_IMAGE_URI`：代表包含輸入圖片之 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `IMAGE_MIME`：代表圖片 MIME 類型的字串。可接受的值如下：
  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `image/heic`
  - `image/heif`
- `CLOUD_STORAGE_VIDEO_URI`：代表包含輸入影片之 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片之 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `OUTPUT_RESOLUTION`：


  選用：代表影片輸出解析度的字串。若未提供，輸出預設為 720p。


  `gemini-omni-1.2-flash` 與
  `gemini-omni-1.1-flash-preview` 支援以下
  值：
  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`


  `gemini-omni-flash-preview` 僅支援
  `"720p"`。
- `DURATION`：代表生成之影片檔案長度的字串。允許的字串為 `gemini-omni-1.2-flash` 介於 `3` 到 `15` 之間的整數（預覽模型為 `3` 到 `10`），後面加上代表秒數的 "s"。例如 `"10s"` 或 `"15s"`。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "background": true,
  "input": [
    {
      "type": "text",
      "text": "TEXT_PROMPT Use the image(s) as references to
      generate the video."
    },
    {
      "type": "image",
      "uri": "CLOUD_STORAGE_IMAGE_URI",
      "mime_type": "IMAGE_MIME"
    },
    {
      "type": "video",
      "uri": "CLOUD_STORAGE_VIDEO_URI",
      "mime_type": "VIDEO_MIME"
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "reference_to_video"
    }
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```回應包含一個互動 ID，您將用它來取得所生成的影片。

```
{
  "id":"INTERACTION_ID",
  "status":"in_progress",
  "object":"interaction"
}
```稍後，使用 `INTERACTION_ID` 取得生成的影片：


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `INTERACTION_ID`：請求中的互動 ID。


HTTP 方法與 URL：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer TOKEN" \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell


執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```回應格式與以下內容類似：

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-1.2-flash",
  "status":"completed",
  "usage":{
    "total_tokens":29435,
    "total_input_tokens":150,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "5 second, 9:16 video. Use the image as the first frame."
        },
        {
          "type": "image",
          "uri": "gs://some/path",
          "mime_type": "image/png"
        }
      ]
    },
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    { 
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4" 
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），`model_output` 步驟會在 `steps[].content[].data` 中傳回完整的影片（base64 編碼的位元組字串），並附帶 `"mime_type": "video/mp4"`，而不是 `uri`：

```
{
  "type": "model_output",
  "content": [
    {
      "type": "video",
      "data": "BASE64_ENCODED_VIDEO",
      "mime_type": "video/mp4"
    }
  ]
}
```

<br />

## 使用 Veo 與素材圖片生成影片

請執行下列操作：
<br />


### Console

1.
   在 Google Cloud 控制台中，前往 **Agent Platform \> Agent Platform Studio** 頁面。


   [前往 Agent Platform Studio](https://console.cloud.google.com/vertex-ai/studio/media/generate;tab=video)
2.
   按一下 **Generate media**。

3.
   按一下 **Video**。

4. 在 **Task** 選單中，選取 **Reference-to-video (Subject)**。

5. 在 **Model** 選單中，從可用的選項中選取一個模型。

   > [!NOTE]
   > **Note:** 使用主體圖片時，`veo-3.1-generate-001` 僅傳回 8 秒的影片。

6. 在 **Subject Images** 區段中，按一下 **Add**。

   此時會顯示檔案選取對話框。從您的
   電腦中選擇一到三張圖片上傳。
7. 選用：在 **Parameters** 區段中，調整以下設定：

   - **Aspect ratio**：選取 **16:9** 或 **9:16**。
   - **Number of results**：調整滑桿或輸入介於 **1** 到 **4** 之間的值。
   - **Video length**：選取 **8**、**6** 或 **4** 秒。
   - **Output resolution**：選取下列其中之一：
     - **720p**
     - **1080p**
     - **4k**
8. 選用：在 **Safety** 區段中，選取下列其中一種 **Person
   generation** 設定：

   - **Allow (Adults only)**：預設值。僅生成成人人物或臉部。不要生成青少年或兒童人物或臉部。

   - **Don't allow**：不生成人物或臉部。

9. 選用：在 **Advanced options** 區段中，輸入 **Seed** 值，以便
   隨機化影片生成。

10. 在 **Prompt** 方塊中，輸入描述要生成之影片的文字提示詞。

11. 按一下 **Run**。

### Python

#### Install

```
pip install --upgrade google-genai
```


如需進一步資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

```python
import time
from google import genai
from google.genai.types import GenerateVideosConfig, Image, VideoGenerationReferenceImage

client = genai.Client()

# TODO(developer): Update and un-comment below line
# output_gcs_uri = "gs://your-bucket/your-prefix"

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt="A person walks in carrying a vase full of flowers and places the vase on a kitchen table.",
    config=GenerateVideosConfig(
        reference_images=[
            VideoGenerationReferenceImage(
                image=Image(
                    gcs_uri="gs://cloud-samples-data/generative-ai/image/vase.png",
                    mime_type="image/png",
                ),
                reference_type="asset",
            ),
        ],
        aspect_ratio="9:16",
        output_gcs_uri=output_gcs_uri,
    ),
)

while not operation.done:
    time.sleep(15)
    operation = client.operations.get(operation)
    print(operation)

if operation.response:
    print(operation.result.generated_videos[0].video.uri)

# Example response:
# gs://your-bucket/your-prefix
```

### REST

如需進一步瞭解 Veo API，請參閱以下內容：

- [方法：
  `endpoints.predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict)
- [`VideoGenerationModelInstance`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance.md.txt)
- [`VideoGenerationModelParams`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelParams.md.txt)
- [`VideoGenerationModelResult`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelResult.md.txt)

1. 使用下列指令傳送影片生成請求。這個
   請求會啟動一項長時間執行作業，並將輸出儲存到您指定的
   Cloud Storage 值區。


   使用任何請求資料之前，
   請先進行以下替換：
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `MODEL_ID`：代表要使用之模型 ID 的字串。支援的模型如下：
     - `veo-3.1-generate-001`
     - `veo-3.1-fast-generate-001`
   - `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
   - `BASE64_ENCODED_IMAGE`：base64 位元組編碼的主體圖片。您可以重複此欄位與 `mimeType`，最多指定三張主體圖片。
   -
     `IMAGE_MIME_TYPE`：輸入圖片的 MIME
     類型。僅限下列其中之一：

     - `image/jpeg`
     - `image/png`


     您可以重複此欄位與 `bytesBase64Encoded`，最多指定
     三張主體圖片。
   -
     `ASPECT_RATIO`：選用：
     生成影片的長寬比。僅限下列其中之一：

     - `"16:9"`
     - `"9:16"`

     預設值為 `"16:9"`。
   - `OUTPUT_STORAGE_URI`：選用：用來儲存輸出影片的 Cloud Storage 值區。若未提供，回應中會傳回 Base64 位元組編碼的影片。例如：`gs://video-bucket/output/`。
   - `RESPONSE_COUNT`：您要生成的影片檔案數量。可接受的整數值：1-4。
   -
     `VIDEO_RESOLUTION`：
     選用：生成影片的解析度。僅限下列
     其中之一：

     - `"720p"`
     - `"1080p"`
     - `"4k"`（僅 `veo-3.1-generate-001`）


     預設值為 `"720p"`。
   - **其他選用參數**

     依您的使用案例使用以下選用變數。在 `"parameters": {}` 物件中加入下列部分或全部參數。

     ```
     "parameters": {
       "aspectRatio": "ASPECT_RATIO",
       "negativePrompt": "NEGATIVE_PROMPT",
       "personGeneration": "PERSON_SAFETY_SETTING",
       // "resolution": RESOLUTION, // Veo 3 models only
       "sampleCount": RESPONSE_COUNT,
       "seed": SEED_NUMBER
     }
     ```     - `ASPECT_RATIO`：選用：描述生成影片長寬比的字串值。您可以使用以下值：
       - `"16:9"`（橫向）
       - `"9:16"`（直向）

       預設值為 `"16:9"`
     - `NEGATIVE_PROMPT`：選用：描述您希望防止模型生成之內容的字串值。
     - `PERSON_SAFETY_SETTING`：選用：控制生成人物或臉部之安全性設定的字串值。您可以使用以下值：
       - `"allow_adult"`：僅允許生成成人人物與臉部。
       - `"disallow"`：不生成人物或臉部。

       預設值為 `"allow_adult"`。
     - `RESOLUTION`：選用：控制生成影片解析度的字串值。**僅 Veo 3 模型支援。** 您可以使用以下值：
       - `"720p"`
       - `"1080p"`
       - `"4k"`（僅 Veo 3.1 Preview 模型）

       預設值為 `"720p"`。
     - `RESPONSE_COUNT`：選用。描述要生成之影片數量的整數值。可接受的值範圍為 `1`-`4`。
     - `SEED_NUMBER`：選用。模型用來生成確定性影片的 uint32 值。在不變更其他參數的情況下，於請求中指定種子編號可引導模型產生相同的影片。可接受的值範圍為 `0`-`4294967295`。


   HTTP 方法與 URL：

   ```
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning
   ```


   請求 JSON 主體：

   ```
   {
     "instances": [
       {
         "prompt": "TEXT_PROMPT",
         // The following fields can be repeated for up to three total
         // images.
         "referenceImages": [
           {
             "image": {
               "bytesBase64Encoded": "BASE64_ENCODED_IMAGE",
               "mimeType": "IMAGE_MIME_TYPE"
             },
             "referenceType": "asset"
           }
         ]
       }
     ],
     "parameters": {
       "aspectRatio":, "ASPECT_RATIO,
       "durationSeconds": 8,
       "storageUri": "OUTPUT_STORAGE_URI",
       "sampleCount": RESPONSE_COUNT,
       "resolution": "VIDEO_RESOLUTION
     }
   }
   ```

   如要傳送請求，請選擇下列其中一種方式：

   #### curl

   > [!NOTE]
   > **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中，
   並執行下列指令：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning"
   ```

   #### PowerShell

   > [!NOTE]
   > **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
       -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning" | Select-Object -Expand Content
   ```   此請求會傳回帶有唯一作業 ID 的完整作業名稱。請使用這個完整作業名稱來輪詢影片生成請求的狀態。

   ```
   {
     "name":
     "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/a1b07c8e-7b5a-4aba-bb34-3e1ccb8afcc8"
   }
   ```

   <br />

2. 選用：檢查影片生成長時間執行
   作業的狀態。


   使用任何請求資料之前，
   請先進行以下替換：
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
   - <var translate="no">MODEL_ID</var>：要使用的模型 ID。
   - <var translate="no">OPERATION_ID</var>：原始生成影片請求所傳回的唯一作業 ID。


   HTTP 方法與 URL：

   ```
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation
   ```


   請求 JSON 主體：

   ```
   {
     "operationName": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/OPERATION_ID"
   }
   ```

   如要傳送請求，請選擇下列其中一種方式：

   #### curl

   > [!NOTE]
   > **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中，
   並執行下列指令：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation"
   ```

   #### PowerShell

   > [!NOTE]
   > **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
       -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation" | Select-Object -Expand Content
   ```   此請求會傳回作業相關資訊，包括作業是否仍在執行或已完成。

   #### Response

   ```
   {
     "name": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/OPERATION_ID",
     "done": true,
     "response": {
       "raiMediaFilteredCount": 0,
       "@type": "type.googleapis.com/cloud.ai.large_models.vision.GenerateVideoResponse",
       "videos": [
         {
           "gcsUri":"gs://BUCKET_NAME/TIMESTAMPED_FOLDER/sample_0.mp4",
           "mimeType": "video/mp4"
         }
       ]
     }
   }
   ```

   <br />

<br />

## 後續步驟

- [影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt)

- [生成影片的最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt)

- [從文字生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt)

- [從圖片生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt)

- [從第一個與最後一個影片
  影格生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames)

- [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt)

- [編輯影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt)

- [放大影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/upscale-videos.md.txt)

- [瞭解 Gemini Enterprise Agent Platform 上 Veo 的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)