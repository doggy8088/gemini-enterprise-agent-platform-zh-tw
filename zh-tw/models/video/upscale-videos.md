---
title: "影片升頻"
original_title: "Upscale Videos"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/upscale-videos"
lastmod: "2026-11-24T17:56:24+00:00"
---

您可以使用 Gemini Omni 1.2 Flash，透過 Agent Platform API 將影片從較低解析度（360p 或 720p）提升至較高解析度（720p、1080p 或 4K）。獨立影片升頻功能讓您能以較低解析度反覆調整提示詞，只對最終選定的影片進行升頻，來源可以是前一輪生成的影片，也可以是先前生成並儲存在 Cloud Storage 中的影片。

> [!NOTE]
> **注意：** 獨立影片升頻功能是針對 Gemini Omni 模型生成的影片所設計與最佳化。如果您對非 Gemini Omni 生成的影片進行升頻，輸出品質可能會有所差異。

以下模型支援影片升頻：

#### 按一下展開支援的模型

- [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)

## 支援的解析度與規格

獨立影片升頻支援以下解析度轉換和輸入限制：

- **360p input video**：升頻至 `720p` 或 `1080p`。不支援在單一請求中直接從 `360p` 升頻至 `4k`。
- **720p input video**：升頻至 `1080p` 或 `4k`。不支援從 `1080p` 升頻至 `4k`。
- **Aspect ratios**：`16:9`（橫向）或 `9:16`（直向）。
- **Frame rate**：每秒 24 個影格（在輸出影片中保留）。
- **Duration**：最長 15 秒。
- **Token usage and pricing**：獨立影片升頻會略過文字推理，且一律產生零輸入 tokens（`total_input_tokens: 0`）。輸出影片 tokens 依來源與目標解析度組合，按與其他所有 Omni 1.2 Flash 任務相同的輸出影片 token 價格計費（`360p` 至 `720p` 以及 `720p` 至 `1080p` 為每秒 `2,896` 個輸出影片 tokens，`360p` 至 `1080p` 為每秒 `5,792` 個，`720p` 至 `4k` 為每秒 `11,584` 個）。

## 請求要求

傳送獨立影片升頻請求時，請確保您的請求符合以下要求：

- **Specify `task: "upscale"`**：您必須將 `generation_config.video_config.task` 設定為 `"upscale"`。如果您省略 `task: "upscale"`，API 會將該請求解讀為影片編輯（`"edit"`）作業。
- **Specify a target `resolution`**：您必須在 `response_format` 中指定目標 `resolution`（`"720p"`、`"1080p"` 或 `"4k"`）。省略目標 `resolution` 會傳回錯誤。
- **Provide a video source**：在 `input` 中提供輸入影片（`"type": "video"`），或設定 `previous_interaction_id`，對緊接在前的一個有狀態輪次中生成的影片進行升頻。在多輪互動中，定位要升頻的影片時只會考量緊接在前的一輪。
- **Optional parameters**：您可以指定 `generation_config.seed` 以獲得可重現的輸出，並附加自訂中繼資料[標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt)（`labels`）來整理請求並追蹤計費費用。

[在 Colab 中試用 Gemini Omni](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)

## 開始之前

1. 為您的環境設定驗證。

   選取您打算如何使用本頁範例的分頁：

   ### Console


   當您使用 Google Cloud 控制台存取 Google Cloud 服務和 API 時，不需要設定驗證。

   ### REST


   如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。
   1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
   2. 如果您使用外部身分提供者 (IdP)，必須先 [使用您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   如要進一步瞭解，請參閱 Google Cloud 驗證文件中的[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 使用 Omni 1.2 Flash 進行影片升頻

如要使用 Omni 1.2 Flash 進行影片升頻，請選取以下其中一種互動模式：

### REST

影片升頻可能需要一分鐘以上才能完成。您可以視工作流程，從多種互動模式中選擇：

- **Synchronous: stateless (uploaded video)**：將 `store` 設定為 `false`，在單一請求中對來自 Cloud Storage 的 360p 或 720p 影片進行升頻，且不在伺服器上保留互動狀態。
- **Synchronous: stateful (previous turn)**：引用緊接在前的一個有狀態輪次的 `previous_interaction_id`，對先前生成的 360p 或 720p 影片進行升頻。
- **Synchronous: stateful streaming**：將 `store` 和 `stream` 都設定為 `true`，在單一 `step.delta` 事件（`"type": "video"`）中串流互動狀態更新和輸出影片。
- **Asynchronous**：將 `background` 設定為 `true`，在背景執行影片升頻，稍後再使用互動 ID 擷取結果。

已儲存和非同步的互動最多保留 7 天。

當您在 `response_format` 中設定 `"delivery": "uri"` 時，也必須指定 `gcs_uri`。當 `"delivery"` 為 `"uri"` 時省略 `gcs_uri`，會傳回 `400 INVALID_ARGUMENT` 錯誤。

一元回應會在 `steps[].content[].uri` 中傳回 Cloud Storage URI，串流回應則在 `delta.uri` 中傳回。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery": "inline"` 並省略 `gcs_uri`（當 `"delivery"` 為 `"inline"` 時不支援 `gcs_uri`）。使用內嵌傳遞時，影片輸出會以 base64 編碼的位元組字串形式，連同 `"mime_type": "video/mp4"` 一起在 `steps[].content[].data`（一元 `POST` 和 `GET`）或 `delta.data`（SSE `step.delta`）中傳回。與文字或音訊增量不同，內嵌影片不會跨多個 `step.delta` 事件分段傳遞，每部升頻後的影片都會在單一 `step.delta` 事件中以一個完整的 base64 酬載傳遞。

對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配 `gcs_uri`，避免龐大的 HTTP 或單一事件 SSE 回應酬載。

如要進一步瞭解如何搭配 Interactions API 使用 Gemini Omni 模型，請參閱 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt)。

### Synchronous: stateless


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
- `CLOUD_STORAGE_VIDEO_URI`：代表含有輸入影片（360p 或 720p，最長 15 秒）的 Cloud Storage URI 的字串。例如：`"gs://video-bucket/input/video.mp4"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存升頻後影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設定為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery": "inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `OUTPUT_RESOLUTION`：必填：代表目標輸出解析度的字串。支援的值取決於輸入影片解析度：
  - 對於 360p 輸入影片：`"720p"` 或 `"1080p"`
  - 對於 720p 輸入影片：`"1080p"` 或 `"4k"`


HTTP 方法和 URL：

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
      "resolution": "OUTPUT_RESOLUTION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "upscale"
    }
  }
}
```

如要傳送請求，請選擇以下其中一個選項：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
回應包含一個互動，其中含有升頻後的輸出影片和零輸入 tokens。

```
{
  "id": "INTERACTION_ID",
  "model": "gemini-omni-1.2-flash",
  "status": "completed",
  "usage": {
    "total_tokens": 28960,
    "total_input_tokens": 0,
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28960
      }
    ],
    "total_output_tokens": 28960
  },
  "steps": [
    { 
      "type": "model_output",
      "content": [
        {
          "type": "video",
          "uri": "gs://some/output_path/123.mp4",
          "mime_type": "video/mp4" 
        }
      ]
    }
  ],
  "object": "interaction",
  "role": "model",
  "created": "2026-11-05T02:17:56Z",
  "updated": "2026-11-05T02:17:56Z"
}
```

### Synchronous: stateful


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
- `PREVIOUS_INTERACTION_ID`：緊接在前的一個有狀態輪次的互動 ID，該輪次生成了 360p 或 720p 影片（最長 15 秒）。
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存升頻後影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設定為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery": "inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `OUTPUT_RESOLUTION`：必填：代表目標輸出解析度的字串。支援的值取決於前一輪的影片解析度：
  - 對於 360p 影片：`"720p"` 或 `"1080p"`
  - 對於 720p 影片：`"1080p"` 或 `"4k"`


HTTP 方法和 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "background": false,
  "store": true,
  "stream": false,
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Upsample video."
        }
      ]
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "resolution": "OUTPUT_RESOLUTION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "upscale"
    }
  }
}
```

如要傳送請求，請選擇以下其中一個選項：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
回應包含一個互動，其中含有升頻後的輸出影片和零輸入 tokens。

```
{
  "id": "INTERACTION_ID",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "model": "gemini-omni-1.2-flash",
  "status": "completed",
  "usage": {
    "total_tokens": 28960,
    "total_input_tokens": 0,
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28960
      }
    ],
    "total_output_tokens": 28960
  },
  "steps": [
    { 
      "type": "model_output",
      "content": [
        {
          "type": "video",
          "uri": "gs://some/output_path/123.mp4",
          "mime_type": "video/mp4" 
        }
      ]
    }
  ],
  "object": "interaction",
  "role": "model",
  "created": "2026-11-05T02:17:56Z",
  "updated": "2026-11-05T02:17:56Z"
}
```
使用 `INTERACTION_ID` 取得升頻後的影片：


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `INTERACTION_ID`：請求中的互動 ID。


HTTP 方法和 URL：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

如要傳送請求，請選擇以下其中一個選項：

#### curl


執行以下指令：

```
curl -X GET \
     -H "Authorization: Bearer TOKEN" \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell


執行以下指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```
回應的格式與以下類似：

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


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），`model_output` 步驟會在 `steps[].content[].data` 中以 base64 編碼的位元組字串傳回完整影片，連同 `"mime_type": "video/mp4"`，而不是 `uri`：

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

### Synchronous: stateful streaming


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
- `CLOUD_STORAGE_VIDEO_URI`：代表含有輸入影片（360p 或 720p，最長 15 秒）的 Cloud Storage URI 的字串。例如：`"gs://video-bucket/input/video.mp4"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存升頻後影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設定為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery": "inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `OUTPUT_RESOLUTION`：必填：代表目標輸出解析度的字串。支援的值取決於輸入影片解析度：
  - 對於 360p 輸入影片：`"720p"` 或 `"1080p"`
  - 對於 720p 輸入影片：`"1080p"` 或 `"4k"`


HTTP 方法和 URL：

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
      "resolution": "OUTPUT_RESOLUTION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "upscale"
    }
  }
}
```

如要傳送請求，請選擇以下其中一個選項：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
回應是含有升頻後輸出影片的 Server-Sent Events (SSE) 串流。

```
event: interaction.created
data: {"interaction":{"id":"INTERACTION_ID","status":"in_progress","object":"interaction","model":"gemini-omni-1.2-flash"},"event_type":"interaction.created"}

event: interaction.status_update
data: {"interaction_id":"INTERACTION_ID","status":"in_progress","event_type":"interaction.status_update"}

event: step.start
data: {"index":0,"step":{"type":"model_output"},"event_type":"step.start"}

event: step.delta
data: {"index":0,"delta":{"mime_type":"video/mp4","uri":"gs://some/output_path/123.mp4","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.stop
data: {"index":0,"event_type":"step.stop"}

event: interaction.completed
data: {"interaction":{"id":"INTERACTION_ID","status":"completed","usage":{"total_tokens":28960,"total_input_tokens":0,"total_output_tokens":28960,"output_tokens_by_modality":[{"modality":"video","tokens":28960}]},"created":"2026-11-05T21:26:20Z","updated":"2026-11-05T21:26:20Z","event_id":"EVENT_ID","object":"interaction","model":"gemini-omni-1.2-flash"},"event_id":"EVENT_ID","event_type":"interaction.completed"}

event: done
data: [DONE]
```


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），影片 `step.delta` 事件會在 `delta.data` 中以 base64 編碼字串傳回影片位元組，連同 `"mime_type": "video/mp4"`，而不是 `delta.uri`：

```
event: step.delta
data: {"index":0,"delta":{"mime_type":"video/mp4","data":"BASE64_ENCODED_VIDEO","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}
```


與文字（`"type": "text"`）或音訊（`"type": "audio"`）增量不同，內嵌影片不會跨多個 `step.delta` 事件分段傳遞。每部升頻後的影片都會在單一 `step.delta` 事件（`"type": "video"`）中以一個完整的 base64 編碼酬載傳遞。不要跨多個影片 `step.delta` 事件串連 `delta.data`。
對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配 Cloud Storage 值區（`gcs_uri`），避免龐大的單一事件 SSE 酬載。
使用 `INTERACTION_ID` 搭配 \`?stream=true\` 來串流已儲存的互動和升頻後的影片：


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `INTERACTION_ID`：請求中的互動 ID。


HTTP 方法和 URL：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true
```

如要傳送請求，請選擇以下其中一個選項：

#### curl


執行以下指令：

```
curl -X GET \
     -H "Authorization: Bearer TOKEN" \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true"
```

#### PowerShell


執行以下指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true" | Select-Object -Expand Content
```
回應是 Server-Sent Events (SSE) 串流，格式與以下類似：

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


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），影片 `step.delta` 事件會在 `delta.data` 中以 base64 編碼字串傳回影片位元組，連同 `"mime_type": "video/mp4"`，而不是 `delta.uri`：

```
event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","data":"BASE64_ENCODED_VIDEO","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}
```


與文字（`"type": "text"`）或音訊（`"type": "audio"`）增量不同，內嵌影片不會跨多個 `step.delta` 事件分段傳遞。每部生成的影片都會在單一 `step.delta` 事件（`"type": "video"`）中以一個完整的 base64 編碼酬載傳遞。不要跨多個影片 `step.delta` 事件串連 `delta.data`。
對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配 Cloud Storage 值區（`gcs_uri`），避免龐大的單一事件 SSE 酬載。

### Asynchronous


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
- `CLOUD_STORAGE_VIDEO_URI`：代表含有輸入影片（360p 或 720p，最長 15 秒）的 Cloud Storage URI 的字串。例如：`"gs://video-bucket/input/video.mp4"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存升頻後影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設定為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery": "inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `OUTPUT_RESOLUTION`：必填：代表目標輸出解析度的字串。支援的值取決於輸入影片解析度：
  - 對於 360p 輸入影片：`"720p"` 或 `"1080p"`
  - 對於 720p 輸入影片：`"1080p"` 或 `"4k"`


HTTP 方法和 URL：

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
      "resolution": "OUTPUT_RESOLUTION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "upscale"
    }
  }
}
```

如要傳送請求，請選擇以下其中一個選項：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
回應包含一個互動 ID，您可以使用它來擷取升頻後的影片。

```
{
  "id": "INTERACTION_ID",
  "status": "in_progress",
  "object": "interaction"
}
```
稍後，使用 `INTERACTION_ID` 取得升頻後的影片：


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `INTERACTION_ID`：請求中的互動 ID。


HTTP 方法和 URL：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

如要傳送請求，請選擇以下其中一個選項：

#### curl


執行以下指令：

```
curl -X GET \
     -H "Authorization: Bearer TOKEN" \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell


執行以下指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```
回應的格式與以下類似：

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


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），`model_output` 步驟會在 `steps[].content[].data` 中以 base64 編碼的位元組字串傳回完整影片，連同 `"mime_type": "video/mp4"`，而不是 `uri`：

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

## 後續步驟

- [影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt)

- [生成影片的最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt)

- [從文字提示詞生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt)

- [從圖片生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt)

- [使用影片的第一個和最後一個影格生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames)

- [從參考資料生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt)

- [編輯影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt)

- [延長影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt)

- [瞭解 Gemini Enterprise Agent Platform 上 Veo 的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)